"use client";

import { FormEvent, KeyboardEvent, useEffect, useMemo, useRef, useState } from "react";

import { apiPost } from "@/lib/api";
import type { UniversalAgentRunRequest, UniversalAgentRunResponse } from "@/types/agent";

type ChatMessage = {
  id: string;
  role: "user" | "assistant";
  content: string;
  route?: string;
  tool?: string | null;
  subagent?: string | null;
  isError?: boolean;
};

const WELCOME_MESSAGE: ChatMessage = {
  id: "welcome",
  role: "assistant",
  content: "Universal agent ready. Send a prompt to test orchestration.",
};

export function UniversalAgentPlayground() {
  const [draft, setDraft] = useState<string>("");
  const [messages, setMessages] = useState<ChatMessage[]>([WELCOME_MESSAGE]);
  const [isLoading, setIsLoading] = useState<boolean>(false);
  const listRef = useRef<HTMLDivElement | null>(null);

  const isSubmitDisabled = useMemo<boolean>(() => {
    return isLoading || draft.trim().length === 0;
  }, [isLoading, draft]);

  useEffect(() => {
    const container = listRef.current;
    if (!container) {
      return;
    }
    container.scrollTop = container.scrollHeight;
  }, [messages, isLoading]);

  const appendMessage = (message: ChatMessage) => {
    setMessages((prev) => [...prev, message]);
  };

  const onSubmit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    const nextMessage = draft.trim();
    if (!nextMessage) {
      return;
    }

    appendMessage({
      id: `user-${Date.now()}`,
      role: "user",
      content: nextMessage,
    });

    setDraft("");
    setIsLoading(true);

    const payload: UniversalAgentRunRequest = {
      message: nextMessage,
    };

    try {
      const response = await apiPost<UniversalAgentRunRequest, UniversalAgentRunResponse>(
        "/api/v1/agent/run",
        payload,
      );
      appendMessage({
        id: `assistant-${Date.now()}`,
        role: "assistant",
        content: response.response,
        route: response.route,
        tool: response.used_tool,
        subagent: response.used_subagent,
      });
    } catch (requestError) {
      const normalizedError = requestError instanceof Error ? requestError.message : "Unknown error";
      appendMessage({
        id: `assistant-error-${Date.now()}`,
        role: "assistant",
        content: normalizedError,
        isError: true,
      });
    } finally {
      setIsLoading(false);
    }
  };

  const onInputKeyDown = (event: KeyboardEvent<HTMLTextAreaElement>) => {
    if (event.key === "Enter" && !event.shiftKey) {
      event.preventDefault();
      event.currentTarget.form?.requestSubmit();
    }
  };

  return (
    <section className="mx-auto flex h-[82vh] w-full max-w-4xl flex-col overflow-hidden rounded-3xl border border-slate-200 bg-white shadow-lg">
      <header className="border-b border-slate-200 px-4 py-3">
        <h1 className="text-sm font-semibold tracking-wide text-slate-900">Universal Agent Chat</h1>
      </header>

      <div ref={listRef} className="flex-1 space-y-3 overflow-y-auto bg-slate-50 p-4">
        {messages.map((message) => (
          <article
            key={message.id}
            className={`max-w-[85%] rounded-2xl px-4 py-3 text-sm shadow-sm ${
              message.role === "user"
                ? "ml-auto bg-teal-700 text-white"
                : message.isError
                  ? "mr-auto bg-rose-100 text-rose-900"
                  : "mr-auto bg-white text-slate-900"
            }`}
          >
            <p className="whitespace-pre-wrap">{message.content}</p>
            {message.role === "assistant" && !message.isError && message.route ? (
              <p className="mt-2 text-xs text-slate-500">
                {message.route}
                {message.tool ? ` · ${message.tool}` : ""}
                {message.subagent ? ` · ${message.subagent}` : ""}
              </p>
            ) : null}
          </article>
        ))}
        {isLoading ? (
          <article className="mr-auto max-w-[85%] rounded-2xl bg-white px-4 py-3 text-sm text-slate-500 shadow-sm">
            Agent is thinking...
          </article>
        ) : null}
      </div>

      <form onSubmit={onSubmit} className="border-t border-slate-200 bg-white p-3">
        <div className="flex items-end gap-2">
          <textarea
            id="message"
            name="message"
            value={draft}
            onChange={(event) => setDraft(event.target.value)}
            onKeyDown={onInputKeyDown}
            rows={2}
            className="max-h-40 min-h-12 flex-1 resize-y rounded-xl border border-slate-300 bg-white px-3 py-2 text-sm text-slate-900 outline-none transition focus:border-teal-500 focus:ring-2 focus:ring-teal-200"
            placeholder="Type a message..."
          />
          <button
            type="submit"
            disabled={isSubmitDisabled}
            className="inline-flex h-10 items-center rounded-xl bg-teal-700 px-4 text-sm font-semibold text-white transition hover:bg-teal-800 disabled:cursor-not-allowed disabled:bg-slate-400"
          >
            Send
          </button>
        </div>
        <p className="mt-2 text-xs text-slate-500">Enter to send, Shift+Enter for newline.</p>
      </form>
    </section>
  );
}
