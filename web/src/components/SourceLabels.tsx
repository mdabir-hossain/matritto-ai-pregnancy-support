import type { SourceLabel } from '../api/matrittoClient';

type SourceLabelsProps = {
  sources: SourceLabel[];
};

export function SourceLabels({ sources }: SourceLabelsProps) {
  if (!sources.length) {
    return null;
  }

  return (
    <section className="source-list" aria-label="Sources">
      <div className="source-heading">
        <h3>Source labels</h3>
        <p>Metadata from retrieved development summaries. Raw retrieved chunk text is not shown.</p>
      </div>
      {sources.map((source) => {
        const developmentStatus =
          source.content_status === 'placeholder_summary' ||
          source.content_status === 'metadata_only' ||
          source.reviewed_status === 'needs_review';
        return (
          <details className="source-item" key={`${source.source_id}-${source.chunk_id ?? source.title}`}>
            <summary>
              <span>{source.title}</span>
              <span className="source-compact-meta">
                {compactMeta(source)}
              </span>
            </summary>
            <dl>
              <Meta label="Citation label" value={source.citation_label ?? source.citation} />
              <Meta label="Publisher" value={source.publisher} />
              <Meta label="Region" value={source.region} />
              <Meta label="Evidence level" value={source.evidence_level} />
              <Meta label="Reviewed status" value={source.reviewed_status} />
              <Meta label="Content status" value={source.content_status} />
              <Meta label="Summary type" value={source.summary_type} />
            </dl>
            {developmentStatus ? (
              <p className="source-note">Development summary - requires review before production use.</p>
            ) : null}
          </details>
        );
      })}
    </section>
  );
}

function compactMeta(source: SourceLabel): string {
  return [
    source.publisher ?? 'Publisher not listed',
    source.region ?? 'Region not listed',
    `review: ${source.reviewed_status}`,
    `content: ${source.content_status ?? 'not listed'}`
  ].join(' | ');
}

function Meta({ label, value }: { label: string; value?: string | null }) {
  return (
    <div>
      <dt>{label}</dt>
      <dd>{value ?? 'Not listed'}</dd>
    </div>
  );
}
