-- Glossary auto-link (HTML and EPUB): the first bold run in each chapter that
-- matches a glossary term or alias becomes a link to appendices/glossary.qmd#gl-<slug>.
-- Index comes from data/glossary-index.json (written by scripts/build-glossary.ts).

if not quarto.doc.is_format("html") then return {} end

local skip = { glossary = true, answers = true, ["teacher-guide"] = true, about = true }
-- An EPUB is one document, so there the chapters are told apart by their titles.
local is_epub = quarto.doc.is_format("epub")
local skip_titles = { Glossary = true, Answers = true, ["Teacher guide"] = true,
  ["About the author and the sources"] = true }

local function read_index()
  local base = quarto.project.directory or "."
  local f = io.open(base .. "/data/glossary-index.json", "r")
  if not f then return nil end
  local txt = f:read("*a")
  f:close()
  local ok, data = pcall(quarto.json.decode, txt)
  if ok and type(data) == "table" then return data end
  return nil
end

local index = read_index()
if not index then return {} end

local input = quarto.doc.input_file or ""
input = input:gsub("\\", "/")
local stem = input:match("([^/]+)%.%w+$") or ""
if skip[stem] and not is_epub then return {} end

-- Path to the glossary relative to this document.
local project_dir = (quarto.project.directory or ""):gsub("\\", "/")
local rel = input
if project_dir ~= "" and input:sub(1, #project_dir):lower() == project_dir:lower() then
  rel = input:sub(#project_dir + 2)
end
local prefix = rel:find("/", 1, true) and "../" or ""

local page = is_epub and "" or prefix .. "appendices/glossary.qmd"

local linked, off = {}, false

local function key_of(inl)
  local s = pandoc.utils.stringify(inl):lower()
  s = s:gsub("^%s+", ""):gsub("%s+$", "")
  s = s:gsub("[%.,;:!%?%)%(\"']+$", "")
  return s
end

return {{
  traverse = "topdown",
  Header = function(h)
    if is_epub and h.level == 1 then linked, off = {}, skip_titles[pandoc.utils.stringify(h)] end
    return h, false
  end,
  Link = function(l) return l, false end,
  Div = function(d)
    if d.classes:includes("quiz") or d.classes:includes("answer") then return d, false end
  end,
  Strong = function(s)
    local slug = not off and index[key_of(s)]
    if slug and not linked[slug] then
      linked[slug] = true
      return pandoc.Link({ s }, page .. "#gl-" .. slug, "See glossary",
        pandoc.Attr("", { "gloss-link" })), false
    end
  end,
}}
