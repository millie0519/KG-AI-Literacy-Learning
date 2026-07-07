import { useState, useEffect, useCallback } from "react";

export default function useLocalStorage(key, initialValue) {
  const [state, setState] = useState(() => {
    try {
      const raw = localStorage.getItem(key);
      if (raw) return JSON.parse(raw);
      return typeof initialValue === "function" ? initialValue() : initialValue;
    } catch (e) {
      console.error("useLocalStorage: read error", e);
      return typeof initialValue === "function" ? initialValue() : initialValue;
    }
  });

  useEffect(() => {
    try {
      localStorage.setItem(key, JSON.stringify(state));
    } catch (e) {
      console.error("useLocalStorage: write error", e);
    }
  }, [key, state]);

  const setValue = useCallback((val) => {
    setState((prev) => {
      return typeof val === "function" ? val(prev) : val;
    });
  }, []);

  const remove = useCallback(() => {
    try {
      localStorage.removeItem(key);
      setState(typeof initialValue === "function" ? initialValue() : initialValue);
    } catch (e) {
      console.error("useLocalStorage: remove error", e);
    }
  }, [key, initialValue]);

  return [state, setValue, remove];
}