export type UniversalAgentTraceEvent = {
  node: string;
  detail: string;
};

export type UniversalAgentRunRequest = {
  message: string;
};

export type UniversalAgentRunResponse = {
  response: string;
  route: string;
  needs_user_input: boolean;
  used_tool: string | null;
  used_subagent: string | null;
  trace: UniversalAgentTraceEvent[];
};
