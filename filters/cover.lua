-- The page "The answers to the cover" (front/cover-answers.qmd).
-- PDF: the page moves in front of the contents list, so that it follows the cover, and its
-- pictures are set in a grid (cover-grid in assets/typst/layout.typ).
-- Website and EPUB: the style sheets make the grid, so nothing is changed here.
if not quarto.doc.is_format("typst") then return {} end

local TITLE = "The answers to the cover"
local typst = function(s) return pandoc.RawBlock("typst", s) end

local function Div(el)
  if not el.classes:includes("cover-grid") then return nil end
  local out = pandoc.List({ typst("#cover-grid((") })
  for _, pair in ipairs(el.content) do
    if pair.t == "Div" and pair.classes:includes("pair") then
      out:insert(typst("["))
      out:extend(pair.content)
      out:insert(typst("],"))
    elseif pair.t == "Div" and pair.classes:includes("cover-note") then
      out:insert(typst("grid.cell(colspan: 2)["))
      out:extend(pair.content)
      out:insert(typst("],"))
    end
  end
  out:insert(typst("))"))
  return out
end

local function Pandoc(doc)
  local first, from, to
  for i, b in ipairs(doc.blocks) do
    if b.t == "Header" and b.level == 1 then
      first = first or i
      if from and not to then to = i - 1 end
      if pandoc.utils.stringify(b.content) == TITLE then from = i end
    end
  end
  first = first or 1
  local page, rest = pandoc.List({}), pandoc.List({})
  for i, b in ipairs(doc.blocks) do
    if from and i >= from and i <= (to or #doc.blocks) then page:insert(b) else rest:insert(b) end
  end
  page:insert(typst("#contents()"))
  for i = #page, 1, -1 do rest:insert(first, page[i]) end
  doc.blocks = rest
  return doc
end

return { { Div = Div }, { Pandoc = Pandoc } }
