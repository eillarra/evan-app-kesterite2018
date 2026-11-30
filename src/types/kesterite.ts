import type { EvanContent, EvanFile } from '@evan/types';

/** A public file as returned by the Evan API, including its description. */
export interface KesteriteFile extends EvanFile {
  readonly description: string;
}

/** A content block as returned by the Evan API: the base type plus public files. */
export interface ContentWithFiles extends EvanContent {
  readonly files: KesteriteFile[];
}
