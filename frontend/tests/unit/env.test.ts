import { describe, expect, it } from "vitest";

import { getApiBaseUrl } from "../../src/lib/env";

describe("getApiBaseUrl", () => {
  it("returns default localhost url", () => {
    expect(getApiBaseUrl()).toBe("http://localhost:8000");
  });
});
