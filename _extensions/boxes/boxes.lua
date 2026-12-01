-- Boxes filter: .hands-on (safety="...") and .practice-case (tag="Real|Hypothetical"),
-- with a nested .answer div (collapsed <details> in HTML, printed after the case in print formats).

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
  return { handsOn = "Hands-on", safety = "Safety", practiceCase = "Practice case",
           real = "Real", hypothetical = "Hypothetical", workedAnswer = "Worked answer" }
end
local S = load_strings()

local function esc(s) return (tostring(s):gsub("&", "&amp;"):gsub("<", "&lt;"):gsub(">", "&gt;"):gsub('"', "&quot;")) end
local function is_html() return quarto.doc.is_format("html") end
local function is_typst() return quarto.doc.is_format("typst") end

local function typst_open(color)
  return pandoc.RawBlock("typst",
    '#block(width: 100%, inset: 10pt, radius: 2pt, stroke: (left: 3pt + rgb("' .. color
    .. '"), rest: 0.5pt + luma(150)), above: 1.2em, below: 1.2em)[')
end

local function hands_on(el)
  local safety = el.attributes["safety"]
  if not safety or safety == "" then
    quarto.log.warning("hands-on: missing safety=\"...\" attribute")
  end
  el.attributes["safety"] = nil
  local out = pandoc.List({})
  local safety_line = safety and pandoc.Para({ pandoc.Strong({ pandoc.Str(S.safety .. ":") }),
    pandoc.Space(), pandoc.Str(safety) }) or nil
  if is_html() then
    out:insert(pandoc.RawBlock("html", '<p class="box-title">' .. esc(S.handsOn) .. '</p>'))
    out:extend(el.content)
    if safety_line then
      out:insert(pandoc.Div({ safety_line }, pandoc.Attr("", { "safety" })))
    end
    el.content = out
    return el
  end
  if is_typst() then out:insert(typst_open("#009E73")) end
  out:insert(pandoc.Para({ pandoc.Strong({ pandoc.Str(S.handsOn) }) }))
  out:extend(el.content)
  if safety_line then out:insert(safety_line) end
  if is_typst() then out:insert(pandoc.RawBlock("typst", "]")) end
  return out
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
  local body, answers = pandoc.List({}), pandoc.List({})
  for _, b in ipairs(el.content) do
    if b.t == "Div" and b.classes:includes("answer") then answers:insert(b) else body:insert(b) end
  end
  local out = pandoc.List({})
  if is_html() then
    out:insert(pandoc.RawBlock("html", string.format(
      '<p class="box-title"><span class="case-badge case-%s">%s</span> %s</p>',
      tag:lower(), esc(tag_label), esc(S.practiceCase))))
    out:extend(body)
    for _, a in ipairs(answers) do
      out:insert(pandoc.RawBlock("html", '<details class="answer"><summary>' .. esc(S.workedAnswer) .. '</summary>'))
      out:extend(a.content)
      out:insert(pandoc.RawBlock("html", '</details>'))
    end
    el.content = out
    return el
  end
  if is_typst() then out:insert(typst_open("#0072B2")) end
  out:insert(pandoc.Para({ pandoc.Strong({ pandoc.Str(S.practiceCase .. " [" .. tag_label .. "]") }) }))
  out:extend(body)
  for _, a in ipairs(answers) do
    out:insert(pandoc.Para({ pandoc.Strong({ pandoc.Str(S.workedAnswer .. ".") }) }))
    out:extend(a.content)
  end
  if is_typst() then out:insert(pandoc.RawBlock("typst", "]")) end
  return out
end

function Div(el)
  if el.classes:includes("hands-on") then return hands_on(el) end
  if el.classes:includes("practice-case") then return practice_case(el) end
  return nil
end
