import React, { useState } from "react";

export default function SnippetCard({ snippet, onDelete }) {
  const [copied, setCopied] = useState(false);

  const CATEGORY_LABELS = { style: "스타일", markup: "마크업", script: "스크립트", mixed: "복합" };
  const categoryLabel = CATEGORY_LABELS[(snippet && snippet.category) || "mixed"];

  const handleCopy = async () => {
    try {
      await navigator.clipboard.writeText(snippet.code || "");
      setCopied(true);
      setTimeout(() => setCopied(false), 1300);
    } catch (e) {
      console.error("copy failed", e);
      alert("클립보드에 복사할 수 없습니다.");
    }
  };

  const handleDelete = () => {
    const ok = window.confirm("이 스니펫을 삭제하시겠습니까?");
    if (ok) onDelete(snippet.id);
  };

  return (
    <article className="snippet-card" aria-labelledby={`title-${snippet.id}`}>
      <div className="card-header">
        <div style={{display: 'flex', alignItems: 'center', gap: '8px'}}>
          <span className="category-badge" aria-hidden="true">{categoryLabel}</span>
          <h3 id={`title-${snippet.id}`} className="card-title">{snippet.title}</h3>
        </div>
        <div className="tag-list">
          {Array.isArray(snippet.tags) && snippet.tags.map((t) => (
            <span key={t} className="tag">{t}</span>
          ))}
        </div>
      </div>

      <pre className="code-preview" aria-label={`코드 미리보기 ${snippet.title}`}>
        {snippet.code}
      </pre>

      <div className="card-footer">
        <small className="created">{new Date(snippet.createdAt).toLocaleString()}</small>
        <div className="actions">
          <button aria-label="복사" className="btn" onClick={handleCopy}>
            {copied ? "복사됨" : "복사"}
          </button>
          <button aria-label="삭제" className="btn danger" onClick={handleDelete}>삭제</button>
        </div>
      </div>
    </article>
  );
}
