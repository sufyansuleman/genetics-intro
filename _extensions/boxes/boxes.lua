-- Boxes filter: .activity (safety="...") and .practice-case (tag="Real|Hypothetical"),
-- with a nested .hint div and a nested .answer div (collapsed <details> in HTML, omitted in print formats and EPUB and collected in the answer key).
-- Also .exercise (#cq4-1, #pr4-1, #di4-1), with the same kind of .answer div.

local ext_dir = PANDOC_SCRIPT_FILE and PANDOC_SCRIPT_FILE:match("^(.*)[/\\][^/\\]*$") or "."

local function load_strings()
  for _, p in ipairs({ "components/strings.js", ext_dir .. "/../../components/strings.js" }) do
    local f = io.open(p, "r")
    if f then
      local txt = f:read("*a"); f:close()
      local lines = {}
      for line in (txt .. "\n"):gmatch("(.-)\r?\n") do
        if not line:match("^%s*//") and not line:match("^%s*export%s+const") then lines[#lines + 1] = line end
      end
      local body = table.concat(lines, "\n"):gsub("^%s*", ""):gsub(";%s*$", "")
      local ok, data = pcall(quarto.json.decode, body)
      if ok and data and data.boxes then return data.boxes end
    end
  end
  quarto.log.error("boxes: could not read 'boxes' strings from components/strings.js")
  return { activity = "Activity", safety = "Safety", practiceCase = "Practice case",
           real = "Real", hypothetical = "Hypothetical", answer = "Answer",
           conceptQuestion = "Concept question", problem = "Problem",
           dataInterpretation = "Data interpretation" }
end
local S = load_strings()

local function esc(s) return (tostring(s):gsub("&", "&amp;"):gsub("<", "&lt;"):gsub(">", "&gt;"):gsub('"', "&quot;")) end
local function is_html() return quarto.doc.is_format("html:js") end
local function is_epub() return quarto.doc.is_format("epub") end
local function is_typst() return quarto.doc.is_format("typst") end

local function typst_open(color)
  return pandoc.RawBlock("typst",
    '#block(width: 100%, inset: 10pt, radius: 2pt, stroke: (left: 3pt + rgb("' .. color
    .. '"), rest: 0.5pt + luma(150)), above: 1.2em, below: 1.2em)[#set par(first-line-indent: 0pt, spacing: 0.8em)')
end

-- In an EPUB the box keeps its div, so that the style sheet and the answer links can use it.
local function keep_box(el, blocks)
  if not is_epub() then return blocks end
  el.content = blocks
  return el
end

-- Box title. In print it stays on the same page as the first lines of the box.
local function title_blocks(text)
  local title = pandoc.Para({ pandoc.Strong({ pandoc.Str(text) }) })
  if not is_typst() then return { title } end
  return { pandoc.RawBlock("typst", "#block(sticky: true, above: 0pt)["), title, pandoc.RawBlock("typst", "]") }
end

local function hands_on(el)
  local safety = el.attributes["safety"]
  if not safety or safety == "" then
    quarto.log.warning("activity: missing safety=\"...\" attribute")
  end
  el.attributes["safety"] = nil
  if safety then safety = safety:gsub("'", "’") end
  local shown = safety and safety ~= "No hazards."
  local out = pandoc.List({})
  local safety_line = shown and pandoc.Para({ pandoc.Strong({ pandoc.Str(S.safety .. ".") }),
    pandoc.Space(), pandoc.Str(safety) }) or nil
  if is_html() then
    out:insert(pandoc.RawBlock("html", '<p class="box-title">' .. esc(S.activity) .. '</p>'))
    out:extend(el.content)
    if safety_line then
      out:insert(pandoc.Div({ safety_line }, pandoc.Attr("", { "safety" })))
    end
    el.content = out
    return el
  end
  if is_typst() then out:insert(typst_open("#009E73")) end
  out:extend(title_blocks(S.activity))
  out:extend(el.content)
  if safety_line then out:insert(safety_line) end
  if is_typst() then out:insert(pandoc.RawBlock("typst", "]")) end
  return keep_box(el, out)
end

local function case_number(id)
  local a, b = id:match("^pc(%d+)%-(%d+)$")
  if a then return a .. "." .. b end
  a, b = id:match("^pca(%d+)%-(%d+)$")
  if a then return "A" .. a .. "." .. b end
  return nil
end

-- Splits the content of a practice case or exercise into question and answer blocks.
local function split_answers(el)
  local body, answers = pandoc.List({}), pandoc.List({})
  for _, b in ipairs(el.content) do
    if b.t == "Div" and b.classes:includes("answer") then answers:insert(b) else body:insert(b) end
  end
  return body, answers
end

-- HTML: question blocks and collapsed answers.
-- When the questions and the answers are numbered lists of the same length,
-- put a hidden answer under each question. Otherwise show one answer box.
local function add_html_answers(out, body, answers)
  local qlist
  for i = #body, 1, -1 do
    if body[i].t == "OrderedList" then qlist = body[i]; break end
  end
  local alist = (#answers == 1 and #answers[1].content == 1
    and answers[1].content[1].t == "OrderedList") and answers[1].content[1] or nil
  if qlist and alist and #qlist.content == #alist.content then
    for i, item in ipairs(qlist.content) do
      item:insert(pandoc.RawBlock("html", '<details class="answer"><summary>' .. esc(S.answer) .. '</summary>'))
      item:extend(alist.content[i])
      item:insert(pandoc.RawBlock("html", '</details>'))
    end
    out:extend(body)
  else
    out:extend(body)
    for _, a in ipairs(answers) do
      out:insert(pandoc.RawBlock("html", '<details class="answer"><summary>' .. esc(S.answer) .. '</summary>'))
      out:extend(a.content)
      out:insert(pandoc.RawBlock("html", '</details>'))
    end
  end
end

local function practice_case(el)
  local tag = el.attributes["tag"]
  if tag ~= "Real" and tag ~= "Hypothetical" then
    quarto.log.error("practice-case: required attribute tag=\"Real\" or tag=\"Hypothetical\" is missing or invalid (got "
      .. tostring(tag) .. ")")
    return nil
  end
  el.attributes["tag"] = nil
  local tag_label = (tag == "Real") and S.real or S.hypothetical
  local num = case_number(el.identifier or "")
  local case_title = S.practiceCase .. (num and (" " .. num) or "")
  local body, answers = split_answers(el)
  local out = pandoc.List({})
  if is_html() then
    out:insert(pandoc.RawBlock("html", string.format(
      '<p class="box-title"><span class="case-badge case-%s">%s</span> %s</p>',
      tag:lower(), esc(tag_label), esc(case_title))))
    add_html_answers(out, body, answers)
    el.content = out
    return el
  end
  if is_typst() then out:insert(typst_open("#0072B2")) end
  out:extend(title_blocks(case_title .. " [" .. tag_label .. "]"))
  out:extend(body)
  -- Print formats: answers are collected in appendices/answers.qmd (scripts/build-answers.ts).
  if is_typst() then out:insert(pandoc.RawBlock("typst", "]")) end
  return keep_box(el, out)
end

-- .exercise: concept question (cq), problem (pr) or data interpretation (di).
-- The number comes from the id: pr4-2 is 4.2, pra1-1 is A1.1. No box in any format.
-- scripts/build-answers.ts warns about bad ids and missing answers.
local exercise_kinds = { cq = "conceptQuestion", pr = "problem", di = "dataInterpretation" }

local function exercise_label(id)
  local kind, adv, a, b = id:match("^(%a%a)(a?)(%d+)%-(%d+)$")
  if not exercise_kinds[kind] then return id end
  return S[exercise_kinds[kind]] .. " " .. adv:upper() .. a .. "." .. b .. "."
end

-- True if the label can run into this block.
local function takes_label(b)
  if not b or (b.t ~= "Para" and b.t ~= "Plain") then return false end
  local x = b.content[1]
  return not (x and (x.t == "Image" or (x.t == "Math" and x.mathtype == "DisplayMath")))
end

local function exercise(el)
  local head = pandoc.Inlines({ pandoc.Strong({ pandoc.Str(exercise_label(el.identifier)) }) })
  local title = el.attributes["title"]
  if title and title ~= "" then
    el.attributes["title"] = nil
    if not title:match("[%.%?!]$") then title = title .. "." end
    head:extend({ pandoc.Space(), pandoc.Emph({ pandoc.Str(title) }) })
  end
  local body, answers = split_answers(el)
  if takes_label(body[1]) then
    head:insert(pandoc.Space())
    head:extend(body[1].content)
    body[1] = pandoc.Para(head)
  else
    body:insert(1, pandoc.Para(head))
  end
  if is_html() then
    local out = pandoc.List({})
    add_html_answers(out, body, answers)
    el.content = out
    return el
  end
  -- Print formats: answers are collected in appendices/answers.qmd.
  -- Inside an exercise, figures and tables do not float, and only a table of more than 12 rows may continue on the next page.
  -- The "sticky" block keeps the label from staying alone at the bottom of a page.
  if is_typst() then
    local rows = 0
    pandoc.Div(body):walk({ Table = function(tb)
      local n = 0
      for _, b in ipairs(tb.bodies) do n = n + #b.body end
      rows = math.max(rows, n)
    end })
    if #body > 1 then
      body:insert(2, pandoc.RawBlock("typst", "]"))
      body:insert(1, pandoc.RawBlock("typst", "#block(width: 100%, sticky: true, above: 0pt, below: 0.8em)["))
    end
    body:insert(1, pandoc.RawBlock("typst", "#block(width: 100%, above: 1.4em, below: 1.4em)[\n"
      .. "#set figure(placement: none)\n"
      .. '#show figure.where(kind: "quarto-float-tbl"): set block(breakable: ' .. tostring(rows > 12) .. ')'))
    body:insert(pandoc.RawBlock("typst", "]"))
  end
  return keep_box(el, body)
end

-- .hint inside a practice case: collapsed <details> in HTML, one plain line in print.
local function hint(el)
  if is_html() then
    local out = pandoc.List({ pandoc.RawBlock("html", '<details class="hint"><summary>Hint</summary>') })
    out:extend(el.content)
    out:insert(pandoc.RawBlock("html", '</details>'))
    return out
  end
  local first = el.content[1]
  if first and first.t == "Para" then
    first.content:insert(1, pandoc.Space())
    first.content:insert(1, pandoc.Strong({ pandoc.Str("Hint:") }))
    el.content[1] = first
  end
  return el.content
end

function Div(el)
  if el.classes:includes("hint") then return hint(el) end
  if el.classes:includes("activity") then return hands_on(el) end
  if el.classes:includes("practice-case") then return practice_case(el) end
  if el.classes:includes("exercise") then return exercise(el) end
  return nil
end
