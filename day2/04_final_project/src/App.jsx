import React, { useMemo, useState } from "react";
import useLocalStorage from "./hooks/useLocalStorage";
import SnippetForm from "./components/SnippetForm";
import SearchBar from "./components/SearchBar";
import SnippetList from "./components/SnippetList";

const STORAGE_KEY = "snippo-data";
const CATEGORIES = [
  { key: "all", label: "전체" },
  { key: "style", label: "스타일" },
  { key: "markup", label: "마크업" },
  { key: "script", label: "스크립트" },
  { key: "mixed", label: "복합" },
];

export default function App() {
  const [snippets, setSnippets] = useLocalStorage(STORAGE_KEY, []);
  const [query, setQuery] = useState("");
  const [category, setCategory] = useState("all");

  const addSnippet = (data) => {
    // prepend newest
    setSnippets((prev) => [data, ...prev]);
  };

  const deleteSnippet = (id) => {
    setSnippets((prev) => prev.filter((s) => s.id !== id));
  };

  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase();
    return snippets.filter((s) => {
      // category filter
      if (category && category !== "all") {
        if ((s.category || "mixed") !== category) return false;
      }
      // query filter (title or tags)
      if (!q) return true;
      if (s.title && s.title.toLowerCase().includes(q)) return true;
      if (Array.isArray(s.tags)) {
        return s.tags.some((t) => t.toLowerCase().includes(q));
      }
      return false;
    });
  }, [snippets, query, category]);

  return (
    <div className="app-root">
      <header className="header">
        <h1 className="title">snippo</h1>
        <p className="subtitle">빠른 스니펫 저장소 — 브라우저 로컬에 저장됩니다</p>
      </header>

      <main className="main">
        <SnippetForm onAdd={addSnippet} />

        <div className="divider" aria-hidden="true" />

        <div className="tabs" role="tablist" aria-label="카테고리 탭">
          {CATEGORIES.map((c) => (
            <button
              key={c.key}
              className={`tab ${category === c.key ? "active" : ""}`}
              onClick={() => setCategory(c.key)}
              role="tab"
              aria-selected={category === c.key}
            >
              {c.label}
            </button>
          ))}
        </div>        

        <SearchBar value={query} onChange={(v) => setQuery(v)} />

        <SnippetList items={filtered} onDelete={deleteSnippet} />
      </main>

      <footer className="footer">
        <small>© snippo — local only</small>
      </footer>
    </div>
  );
}
