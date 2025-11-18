declare module "@huggingface/tiny-agents" {
	type StdioServer = {
		command: string;
		args?: string[];
		env?: Record<string, string>;
		cwd?: string;
	};

	type HttpLikeServer =
		| {
				type: "http";
				url: string;
				headers?: Record<string, string>;
		  }
		| {
				type: "sse";
				url: string;
				headers?: Record<string, string>;
		  };

	type ServerConfig = StdioServer | HttpLikeServer;

	interface AgentConfig {
		provider?: string;
		endpointUrl?: string;
		model: string;
		apiKey?: string;
		servers: ServerConfig[];
		prompt?: string;
	}

	export class Agent {
		constructor(config: AgentConfig);
		availableTools: Array<{ name: string; description?: string }>;
		loadTools(): Promise<void>;
		run(
			input: string,
			opts?: { abortSignal?: AbortSignal }
		): AsyncGenerator<unknown>;
	}
}
