import type { ContentWithFiles, KesteriteFile } from '@/types/kesterite';

/**
 * Return a content block's files ordered by stored filename.
 *
 * The legacy filenames start with numeric prefixes (`1-ugent`, `2-uhasselt`,
 * ...), so lexical order reproduces the original sponsor order without an
 * ordering field on Evan's `File`.
 */
export function contentFiles(content: ContentWithFiles | undefined): KesteriteFile[] {
  if (!content?.files) return [];
  return [...content.files].sort((a, b) => a.file.localeCompare(b.file));
}

/** Return the first file of a content block, if any. */
export function firstContentFile(content: ContentWithFiles | undefined): KesteriteFile | undefined {
  return contentFiles(content)[0];
}
