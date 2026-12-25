-- EPUB only. Runs after Quarto has numbered the figures and tables.
--  * Figure and table numbers follow the chapter numbers of the book: 0.1, 4.2, A1.3.
--    A period and not a colon stands after them, as in the PDF.
--  * Removes an attribute that Quarto writes on figures and that is not valid in an EPUB.
if not quarto.doc.is_format("epub") then return {} end

local str = pandoc.utils.stringify

-- Replaces the first number in a caption or a reference, "11.1" or "4", by the new one,
-- and a colon right after it by a period.
local function relabel(el, new)
  local step = 1
  return el:walk({ Str = function(s)
    if step == 1 and s.text:match("%d") then
      step = s.text:match(":$") and 3 or 2
      return pandoc.Str((s.text:gsub("%d[%d%.]*", new, 1):gsub(":$", ".")))
    elseif step == 2 then
      step = 3
      return pandoc.Str((s.text:gsub("^:", ".")))
    end
  end })
end

local function Pandoc(doc)
  local number, chapter, count = {}, nil, {}
  doc = doc:walk({
    traverse = "topdown",
    Header = function(h)
      if h.level == 1 then chapter, count = str(h.content):match("^(A?%d+) "), {} end
    end,
    Div = function(d)
      local kind = d.identifier:match("^(fig)%-") or d.identifier:match("^(tbl)%-")
      if d.classes:includes("quarto-float") and kind then
        count[kind] = (count[kind] or 0) + 1
        number[d.identifier] = (chapter and chapter .. "." or "") .. count[kind]
        d.attributes["alt"] = nil
        local new = number[d.identifier]
        -- The caption is the first text in the figure that starts with "Figure" or "Table".
        local done = false
        return d:walk({ Inlines = function(inl)
          local head = not done and inl[1] and inl[1].t == "Str" and inl[1].text or ""
          if head:match("^Figure") or head:match("^Table") then done = true; return relabel(inl, new) end
        end })
      end
    end,
  })
  return doc:walk({ Link = function(l)
    local new = l.classes:includes("quarto-xref") and number[l.target:match("#(.+)$") or ""]
    if new then l.content = relabel(l.content, new); return l end
  end })
end

return { { Pandoc = Pandoc } }
