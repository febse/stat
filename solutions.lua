-- Removes solution callouts from chapters after `lastSolutionChapter` (_variables.yml).
-- A chapter is identified by the PP-CC prefix of its file name; files without one
-- (index, appendices) keep their solutions.

local function last_solution_chapter()
  local path = pandoc.path.join({ quarto.project.directory, "_variables.yml" })
  local file = assert(io.open(path, "r"))
  local text = "\n" .. file:read("a")
  file:close()
  local value = text:match("\nlastSolutionChapter:%s*[\"']?(%d%d%-%d%d)[\"']?")
  if not value then
    -- Fail rather than publish solutions by accident.
    error('lastSolutionChapter: "PP-CC" is missing in _variables.yml')
  end
  return value
end

local function is_solution(el)
  if not el.classes:includes("callout-note") then return false end
  local title = el.attributes["title"]
  local first = el.content[1]
  if first and first.t == "Header" then title = pandoc.utils.stringify(first) end
  return title ~= nil and title:match("^Solution") ~= nil
end

function Pandoc(doc)
  local name = pandoc.path.filename(quarto.doc.input_file)
  local chapter = name:match("^(%d%d%-%d%d)%-")
  if not chapter or chapter <= last_solution_chapter() then return nil end
  return doc:walk({
    Div = function(el)
      if is_solution(el) then return {} end
    end
  })
end
