-- QR box for interactive models (print only). Usage, right after the printed figure:
--   ::: {.qr-model model="drift-sim" title="Drift"}
--   What the reader can do in the interactive version.
--   :::
-- If assets/qr/<model>.svg exists it is shown; until then a dashed placeholder is printed.
-- In the PDF the figure and its box are kept together and move as one.
-- Dropped from HTML, where the model itself is on the page.
local function is_qr(b) return b.t == "Div" and b.classes:includes("qr-model") end

local function qr_box(el)
  local model = el.attributes["model"] or ""
  local base = (quarto.project.directory or "."):gsub("\\", "/")
  local file = "assets/qr/" .. model .. ".svg"
  local f = io.open(base .. "/" .. file, "r")
  local code
  if f then
    f:close()
    code = '#image("/' .. file .. '", width: 2.2cm, alt: "QR code for the interactive model")'
  else
    code = '#rect(width: 2.2cm, height: 2.2cm, stroke: (paint: rgb("#6C757D"), dash: "dashed"))[#set align(center + horizon); #set text(size: 8pt); QR code]'
  end
  local out = pandoc.List({ pandoc.RawBlock("typst",
    '#block(breakable: false, width: 100%, above: 1em, below: 1.2em, inset: 8pt, stroke: 0.5pt + rgb("#0072B2"), radius: 3pt)[#set par(first-line-indent: 0pt); #set align(left)\n#grid(columns: (2.2cm, 1fr), gutter: 12pt, align: horizon, [' .. code .. '], [') })
  out:insert(pandoc.Para({ pandoc.Strong(pandoc.Str("Interactive version. " .. (el.attributes["title"] or ""))) }))
  out:extend(el.content)
  out:insert(pandoc.RawBlock("typst", "])]"))
  return out
end

function Blocks(blocks)
  local found = false
  for _, b in ipairs(blocks) do if is_qr(b) then found = true end end
  if not found then return nil end
  local out = pandoc.List({})
  for _, b in ipairs(blocks) do
    if not is_qr(b) then
      out:insert(b)
    elseif quarto.doc.is_format("typst") then
      local figure = out:remove()
      out:insert(pandoc.RawBlock("typst", "#place(auto, float: true, block(width: 100%)[#set figure(placement: none)"))
      if figure then out:insert(figure) end
      out:extend(qr_box(b))
      out:insert(pandoc.RawBlock("typst", "])"))
    end
  end
  return out
end
