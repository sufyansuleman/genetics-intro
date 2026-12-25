-- EPUB only, together with filters/epub-labels.lua. The web version and the PDF are not changed.
--  * Chapters are numbered 0 to 10, A1, A2 and main sections 4.1, 4.2 ..., as in the PDF.
--  * Links between chapter files become links inside the book.
--  * Interactive models cannot run in an e-book. Each one becomes a link to its place on the website.
--  * Every question links to its answer in the Answers appendix, and the answer links back.
if not quarto.doc.is_format("epub") then return {} end

local LAST_MAIN = 10
local SITE = "https://sufyansuleman.github.io/genetics-intro/"
local str = pandoc.utils.stringify
local base = (quarto.project.directory or "."):gsub("\\", "/")

-- Every chapter file, with its title and the section that holds each interactive model.
local titles, models, is_chapter = {}, {}, {}
for _, dir in ipairs({ "front", "chapters", "advanced", "appendices" }) do
  for _, name in ipairs(pandoc.system.list_directory(base .. "/" .. dir)) do
    local stem = name:match("^(.+)%.qmd$")
    if stem then
      local section
      for line in io.lines(base .. "/" .. dir .. "/" .. name) do
        line = line:gsub("\r$", "")
        local level, text = line:match("^(##?)%s+(.-)%s*$")
        if level then
          text = text:gsub("%s*{[^}]*}$", "")
          if level == "#" and not titles[stem] then 
            titles[stem] = str(pandoc.read(text, "markdown").blocks)
            is_chapter[titles[stem]] = true
          end
          section = text:lower():gsub("[^%w%s-]", ""):gsub("%s+", "-")
        end
        local model = line:match('^import .-/components/([%w-]+)%.js"')
        if model then models[model] = SITE .. dir .. "/" .. stem .. ".html#" .. section end
      end
    end
  end
end

local kinds = { Question = "q", Concept = "cq", Problem = "pr", Data = "di", Case = "pc" }

-- "Question 4.3." is the label of the block #q4-3.
local function id_of(label)
  local kind, adv, a, b = label:match("^(%a+) (A?)(%d+)%.(%d+)%.?$")
  if kinds[kind or ""] then return kinds[kind] .. adv:lower() .. a .. "-" .. b end
end

local function Pandoc(doc)
  local chapter_id, chapter, count, section, answers = {}, nil, 0, 0, false
  local has_answer = {}

  doc = doc:walk({
    traverse = "topdown",
    Header = function(h)
      if h.level == 1 then
        local title = str(h.content)
        chapter_id[title] = h.identifier
        answers = title == "Answers"
        chapter, section = nil, 0
        if h.identifier == "sec-ch0" then
          chapter = "0"
        elseif is_chapter[title] and not h.classes:includes("unnumbered") then
          count = count + 1
          chapter = count <= LAST_MAIN and tostring(count) or "A" .. (count - LAST_MAIN)
        end
        if chapter then h.content = pandoc.Inlines({ pandoc.Str(chapter), pandoc.Space() }) .. h.content end
        return h, false
      elseif h.level == 2 and chapter and not h.classes:includes("unnumbered") then
        section = section + 1
        h.content = pandoc.Inlines({ pandoc.Str(chapter .. "." .. section), pandoc.Space() }) .. h.content
        return h, false
      end
    end,
    CodeBlock = function(c)
      if not c.classes:includes("{ojs}") then return nil end
      local model = c.text:match("/components/([%w-]+)%.js")
      if not models[model or ""] then
        quarto.log.warning("epub: no web address for the model in: " .. c.text:sub(1, 80))
        return {}
      end
      return pandoc.Div({ pandoc.Para({ pandoc.Link("Open this model on the website", models[model]) }) },
        pandoc.Attr("", { "model-link" })), false
    end,
    Strong = function(s)
      local id = answers and id_of(str(s.content))
      if id then
        has_answer[id] = true
        return pandoc.Span({ pandoc.Strong({ pandoc.Link(s.content, "#" .. id) }) }, pandoc.Attr("answer-" .. id)), false
      end
    end,
  })

  return doc:walk({
    Link = function(l)
      local file, part = l.target:match("([^/]+)%.qmd(#?.*)$")
      if not file or l.target:match("^%a+://") then return nil end
      if part == "" then part = "#" .. (chapter_id[titles[file] or ""] or "") end
      if part == "#" then
        quarto.log.warning("epub: unknown chapter in link " .. l.target)
        return l.content
      end
      l.target = part
      return l
    end,
    Div = function(d)
      if has_answer[d.identifier] then
        d.content:insert(pandoc.Div({ pandoc.Para({ pandoc.Link("See the answer", "#answer-" .. d.identifier) }) },
          pandoc.Attr("", { "answer-link" })))
        return d
      end
    end,
  })
end

return { { Pandoc = Pandoc } }
