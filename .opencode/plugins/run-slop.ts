import { execFile } from "node:child_process"
import { Plugin } from "@opencode/plugin"

interface RunResult {
  stdout: string
  stderr: string
  exitCode: number
}

function runSloperator(cwd: string, path: string): Promise<RunResult> {
  return new Promise((resolve, reject) => {
    execFile(
      "uv",
      ["run", "--no-active", "sloperator.py", path],
      // The timeout stops SlopLang programs that loop forever.
      { cwd, timeout: 60_000 },
      (error, stdout, stderr) => {
        if (!error) resolve({ stdout, stderr, exitCode: 0 })
        else if (typeof error.code === "number") resolve({ stdout, stderr, exitCode: error.code })
        else reject(error)
      },
    )
  })
}

export default Plugin.define({
  id: "run-slop",
  async setup(ctx) {
    await ctx.tool.transform((editor) => {
      editor.add({
        name: "run_slop",
        description: "Run a SlopLang (.slop) file with Sloperator",
        input: {
          type: "object",
          properties: {
            path: {
              type: "string",
              description: "Path to the .slop file, absolute or relative to the project root",
            },
          },
          required: ["path"],
          additionalProperties: false,
        },
        output: {
          type: "object",
          properties: {
            stdout: { type: "string" },
            stderr: { type: "string" },
            exitCode: { type: "number" },
          },
          required: ["stdout", "stderr", "exitCode"],
          additionalProperties: false,
        },
        options: { codemode: false },
        execute: async (input) => {
          const { path } = input as { path: string }
          return { output: await runSloperator(ctx.location.project.directory, path) }
        },
      })
    })
  },
})
