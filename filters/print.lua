-- Print layout (Typst PDF; the first point also for the EPUB). The web version is not changed.
--  * Repeated chapter parts (Recap, Summary ...) get no number and stay out of the contents list.
--  * Links between chapter files become plain text, because the files do not exist in the PDF.
--  * No figure is taller than MAX_H cm.
local is_epub = quarto.doc.is_format("epub")
if not (is_epub or quarto.doc.is_format("typst")) then return {} end

local MAX_H, TEXT_W = 16, 15
local repeated = {
  ["Introduction"] = true, ["Recap"] = true, ["Learning objectives"] = true, ["Activity"] = true,
  ["Interactive model"] = true, ["Self-assessment"] = true, ["Common misconception"] = true, ["Common misconceptions"] = true,
  ["In depth"] = true, ["Practice cases"] = true, ["Summary"] = true,
  ["Concept questions"] = true, ["Problems"] = true, ["Data interpretation"] = true,
}

local function Header(el)
  if el.level ~= 2 then return nil end
  local title = pandoc.utils.stringify(el.content)
  if repeated[title] or title == "Coming next" or title == "Where to go from here" then
    for _, c in ipairs({ "unnumbered", "unlisted" }) do
      if not el.classes:includes(c) then el.classes:insert(c) end
    end
    return el
  end
end

local function Link(el)
  if el.target:match("%.qmd$") or el.target:match("%.qmd#") then return el.content end
end

local function Image(el)
  if not el.src:match("%.svg$") or el.attributes.width or el.attributes.height then return nil end
  local base = (quarto.project.directory or "."):gsub("\\", "/")
  local f = io.open(base .. "/" .. (el.src:match("assets/.*$") or el.src), "r")
  if not f then return nil end
  local w, h = f:read(3000):match('viewBox="[%d%.%-]+[ ,]+[%d%.%-]+[ ,]+([%d%.]+)[ ,]+([%d%.]+)"')
  f:close()
  if w and TEXT_W * h / w > MAX_H then
    el.attributes.height = MAX_H .. "cm"
    return el
  end
end

if is_epub then return { { Header = Header } } end
return { { Header = Header, Link = Link, Image = Image } }
