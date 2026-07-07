import React, { useState } from "react";

export default function SnippetForm({ onAdd }) {
  const [title, setTitle] = useState("");
  const [code, setCode] = useState("");
  const [tagsInput, setTagsInput] = useState("");
  const [category, setCategory] = useState("mixed");

  const CATEGORIES = [
    { key: "style", label: "스타일" },
    { key: "markup", label: "마크업" },
    { key: "script", label: "스크립트" },
    { key: "mixed", label: "복합" },
  ];

  const parseTags = (input) => {
    return input
      .split(",")
      .map((t) => t.trim())
      .filter((t) => t.length > 0)
      .filter((v, i, arr) => arr.findIndex((x) => x.toLowerCase() === v.toLowerCase()) === i);
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    const titleTrim = title.trim();
    if (!titleTrim) {
      alert("제목을 입력해주세요.");
      return;
    }

    const snippet = {
      id: typeof crypto !== "undefined" && crypto.randomUUID ? crypto.randomUUID() : Date.now().toString(),
      title: titleTrim,
      code,
      tags: parseTags(tagsInput),
      category,
      createdAt: new Date().toISOString(),
    };

    onAdd(snippet);
    setTitle("");
    setCode("");
    setTagsInput("");
    setCategory("mixed");
  };

  return (
    <form className="snippet-form" onSubmit={handleSubmit}>
      <div className="form-row">
        <label className="label">
          분류
          <select
            aria-label="분류"
            className="input"
            value={category}
            onChange={(e) => setCategory(e.target.value)}
          >
            {CATEGORIES.map((c) => (
              <option key={c.key} value={c.key}>{c.label}</option>
            ))}
          </select>
        </label>
      </div>
      
      <div className="form-row">
        <label className="label">
          제목
          <input
            aria-label="제목"
            className="input"
            value={title}
            onChange={(e) => setTitle(e.target.value)}
            placeholder="예: Swiper 초기화 코드"
          />
        </label>
      </div>

      <div className="form-row">
        <label className="label">
          코드
          <textarea
            aria-label="코드"
            className="textarea"
            value={code}
            onChange={(e) => setCode(e.target.value)}
            rows={6}
            placeholder={`<script>\n  new Swiper('.swiper', { ... });\n</script>`}
          />
        </label>
      </div>

      <div className="form-row">
        <label className="label">
          태그 (쉼표로 구분)
          <input
            aria-label="태그"
            className="input"
            value={tagsInput}
            onChange={(e) => setTagsInput(e.target.value)}
            placeholder="swiper, carousel, js"
          />
        </label>
      </div>

      <div className="form-actions">
        <button className="btn primary" type="submit">저장</button>
      </div>
    </form>
  );
}
