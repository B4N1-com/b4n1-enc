export declare const SDK_VERSION: string;

export interface RunResult {
  status: number | null;
  stdout: string;
  stderr: string;
}

export interface CryptOptions {
  force?: boolean;
  passphrase?: string;
  passphraseFile?: string;
}

export declare function getBinary(): string;
export declare function run(args: string[], options?: { timeoutSeconds?: number; binary?: string; env?: Record<string, string> }): RunResult;

export declare class EncClient {
  constructor(binaryPath?: string, options?: { passphrase?: string; passphraseFile?: string });
  binary: string;
  passphrase?: string;
  passphraseFile?: string;
  version(): string;
  help(): string;
  licenses(): string;
  demo(): string;
  docs(section?: string, listSections?: boolean): string;
  inspect(file: string, json?: boolean): string;
  seal(input: string, output?: string, opts?: CryptOptions): string;
  open(input: string, output?: string, opts?: CryptOptions): string;
}
