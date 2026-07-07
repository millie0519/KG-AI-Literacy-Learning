import React from "react";

export default function SearchBar({ value, onChange }) {
  return (
    <div className="search-bar">
      <input
        aria-label="검색"
        className="input search-input"
        type="search"
        placeholder="제목 또는 태그로 검색"
        value={value}
        onChange={(e) => onChange(e.target.value)}
      />
    </div>
  );
}
