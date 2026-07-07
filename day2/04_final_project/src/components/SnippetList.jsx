import React from "react";
import SnippetCard from "./SnippetCard";

export default function SnippetList({ items = [], onDelete }) {
  if (!items || items.length === 0) {
    return (
      <div className="empty-list">
        <p>저장된 스니펫이 없습니다. 상단 폼으로 새 스니펫을 추가해보세요.</p>
      </div>
    );
  }

  return (
    <div className="snippet-list">
      {items.map((s) => (
        <SnippetCard key={s.id} snippet={s} onDelete={() => onDelete(s.id)} />
      ))}
    </div>
  );
}
