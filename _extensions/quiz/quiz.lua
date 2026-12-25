-- Quiz filter: ::: {.quiz #id} with "- [ ] option" / "- [x] option" items,
-- each optionally followed by an indented ": feedback" line.
-- Pandoc parses each such item as a DefinitionList inside a list item
-- (term = marker + option text, definition = feedback), so we handle that,
-- plus plain items without feedback.

local ext_dir = PANDOC_SCRIPT_FILE and PANDOC_SCRIPT_FILE:match("^(.*)[/\\][^/\\]*$") or "."

local function load_strings()
  local candidates = { "components/strings.js", ext_dir .. "/../../components/strings.js" }
  for _, p in ipairs(candidates) do
    local f = io.open(p, "r")
    if f then
      local txt = f:read("*a")
      f:close()
      local lines = {}
      for line in (txt .. "\n"):gmatch("(.-)\r?\n") do
        if not line:match("^%s*//") and not line:match("^%s*export%s+const") then
          lines[#lines + 1] = line
        end
      end
      local body = table.concat(lines, "\n"):gsub("^%s*", ""):gsub(";%s*$", "")
      local ok, data = pcall(quarto.json.decode, body)
      if ok and data and data.quiz then return data.quiz end
    end
  end
  quarto.log.error("quiz: could not read quiz strings from components/strings.js")
  return { question = "Question", correct = "Correct", incorrect = "Not quite",
           tryAgain = "Try again", instructions = "" }
end

local S = load_strings()
local dep_added = false

local function esc(s)
  return (tostring(s):gsub("&", "&amp;"):gsub("<", "&lt;"):gsub(">", "&gt;"):gsub('"', "&quot;"))
end

local function inlines_html(inlines)
  return pandoc.write(pandoc.Pandoc({ pandoc.Plain(inlines) }), "html"):gsub("%s+$", "")
end

local function blocks_html(blocks)
  return pandoc.write(pandoc.Pandoc(blocks), "html"):gsub("%s+$", "")
end

-- Detect "[ ]" / "[x]" marker at the start of an inline list.
-- Returns correct (bool), rest (inlines), or nil if no marker.
local function split_marker(inl)
  local first = inl[1]
  if not first or first.t ~= "Str" then return nil end
  local t = first.text
  local n = 1
  local correct
  if t == "[x]" or t == "[X]" or t == "\u{2612}" then
    correct = true
  elseif t == "\u{2610}" then
    correct = false
  elseif t == "[" and inl[2] and inl[2].t == "Space" and inl[3] and inl[3].t == "Str" and inl[3].text == "]" then
    correct = false
    n = 3
  else
    return nil
  end
  local rest = pandoc.Inlines({})
  for i = n + 1, #inl do rest:insert(inl[i]) end
  if rest[1] and rest[1].t == "Space" then rest:remove(1) end
  return correct, rest
end

local function parse_item(item)
  local first = item[1]
  if first and first.t == "DefinitionList" then
    local term, defs = first.content[1][1], first.content[1][2]
    local correct, text = split_marker(term)
    if correct == nil then return nil end
    local fb = {}
    for _, d in ipairs(defs) do for _, b in ipairs(d) do fb[#fb + 1] = b end end
    return { correct = correct, text = text, feedback = fb }
  elseif first and (first.t == "Plain" or first.t == "Para") then
    local correct, text = split_marker(first.content)
    if correct == nil then return nil end
    return { correct = correct, text = text, feedback = {} }
  end
  return nil
end

local function number_label(id)
  local a, b = id:match("^q(%d+)%-(%d+)$")
  if a then return a .. "." .. b end
  a, b = id:match("^qa(%d+)%-(%d+)$")
  if a then return "A" .. a .. "." .. b end
  return id
end

local function letter(i) return string.char(64 + i) end

local function add_dep()
  if dep_added then return end
  dep_added = true
  quarto.doc.add_html_dependency({
    name = "course-quiz",
    version = "1.0.0",
    scripts = { { path = "quiz.js", afterBody = true } },
    stylesheets = { "quiz.css" },
  })
end

function Div(el)
  if not el.classes:includes("quiz") then return nil end

  local id = el.identifier
  if id == "" then
    quarto.log.error("quiz: a .quiz block has no #id; add one, e.g. {.quiz #q3-1}")
    return nil
  end

  local question, options = {}, {}
  for _, b in ipairs(el.content) do
    if b.t == "BulletList" then
      for _, item in ipairs(b.content) do
        local o = parse_item(item)
        if o then options[#options + 1] = o
        else quarto.log.warning("quiz " .. id .. ": list item without [ ] / [x] marker ignored") end
      end
    else
      question[#question + 1] = b
    end
  end

  local n_correct = 0
  for _, o in ipairs(options) do if o.correct then n_correct = n_correct + 1 end end
  if #options < 2 or n_correct ~= 1 then
    quarto.log.error("quiz " .. id .. ": needs 2+ options and exactly one [x]; found "
      .. #options .. " options, " .. n_correct .. " correct")
    return nil
  end

  local label = S.question .. " " .. number_label(id)

  if quarto.doc.is_format("html:js") then
    add_dep()
    local h = {}
    h[#h + 1] = string.format(
      '<div class="quiz" id="%s" data-quiz data-label-correct="%s" data-label-incorrect="%s">',
      esc(id), esc(S.correct), esc(S.incorrect))
    h[#h + 1] = string.format('<div class="quiz-question" id="%s-q"><p class="quiz-num">%s</p>%s</div>',
      esc(id), esc(label), blocks_html(question))
    h[#h + 1] = string.format('<p class="quiz-hint" id="%s-hint">%s</p>', esc(id), esc(S.instructions))
    h[#h + 1] = string.format(
      '<div class="quiz-options" role="radiogroup" aria-labelledby="%s-q" aria-describedby="%s-hint">',
      esc(id), esc(id))
    for i, o in ipairs(options) do
      local oid = id .. "-o" .. i
      h[#h + 1] = '<div class="quiz-option">'
      h[#h + 1] = string.format(
        '<button type="button" class="quiz-choice" role="radio" aria-checked="false" tabindex="%d" data-correct="%s" aria-describedby="%s-fb">'
        .. '<span class="quiz-letter" aria-hidden="true">%s</span><span class="quiz-text">%s</span></button>',
        i == 1 and 0 or -1, tostring(o.correct), esc(oid), letter(i), inlines_html(o.text))
      h[#h + 1] = string.format('<div class="quiz-feedback" id="%s-fb" hidden>%s</div>',
        esc(oid), blocks_html(o.feedback))
      h[#h + 1] = '</div>'
    end
    h[#h + 1] = '</div>'
    h[#h + 1] = '<div class="quiz-status" role="status" aria-live="polite"></div>'
    h[#h + 1] = string.format('<button type="button" class="quiz-retry btn btn-outline-secondary btn-sm" hidden>%s</button>',
      esc(S.tryAgain))
    h[#h + 1] = '</div>'
    return pandoc.RawBlock("html", table.concat(h, "\n"))
  end

  -- Print formats and EPUB: numbered question, lettered options, no feedback.
  local out = pandoc.List({})
  local q = pandoc.List(question)
  local head = pandoc.Inlines({ pandoc.Strong({ pandoc.Str(label .. ".") }), pandoc.Space() })
  if q[1] and (q[1].t == "Para" or q[1].t == "Plain") then
    for _, x in ipairs(q[1].content) do head:insert(x) end
    q[1] = pandoc.Para(head)
  else
    q:insert(1, pandoc.Para(head))
  end
  local items = {}
  for _, o in ipairs(options) do items[#items + 1] = { pandoc.Plain(o.text) } end
  local list = pandoc.OrderedList(items, pandoc.ListAttributes(1, "UpperAlpha", "Period"))
  if quarto.doc.is_format("typst") then
    out:insert(pandoc.RawBlock("typst", "#block(breakable: false, above: 1.2em, below: 1.2em)["))
    out:extend(q)
    out:insert(list)
    out:insert(pandoc.RawBlock("typst", "]"))
  else
    out:extend(q)
    out:insert(list)
    return pandoc.Div(out, pandoc.Attr(id, { "quiz" }))
  end
  return out
end
