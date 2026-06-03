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
        <p>
          Source metadata only. These are development summaries for the local demo, not clinician-reviewed production
          content. Raw retrieved chunk text is not shown.
        </p>
      </div>
      {sources.map((source) => {
        const developmentStatus =
          source.content_status === 'placeholder_summary' ||
          source.content_status === 'metadata_only' ||
          source.reviewed_status === 'needs_review';
        return (
          <details className="source-item" key={`${source.source_id}-${source.chunk_id ?? source.title}`}>
            <summary>
              <span className="source-title">{source.title}</span>
              <span className="source-badges" aria-label="Source metadata badges">
                <Badge value={source.publisher ?? 'publisher not listed'} />
                <Badge value={source.region ?? 'region not listed'} />
                <Badge value={`review: ${source.reviewed_status}`} />
                <Badge value={`content: ${source.content_status ?? 'not listed'}`} />
                <Badge value={`governance: ${source.governance_status ?? governanceStatus(source)}`} />
              </span>
            </summary>
            <dl>
              <Meta label="Citation label" value={source.citation_label ?? source.citation} />
              <div>
                <dt>Source link</dt>
                <dd>
                  {source.citation_url ? (
                    <a href={source.citation_url} target="_blank" rel="noreferrer">Open source metadata link</a>
                  ) : 'Not listed'}
                </dd>
              </div>
              <Meta label="Publisher" value={source.publisher} />
              <Meta label="Region" value={source.region} />
              <Meta label="Evidence level" value={source.evidence_level} />
              <Meta label="Reviewed status" value={source.reviewed_status} />
              <Meta label="Content status" value={source.content_status} />
              <Meta label="Governance status" value={source.governance_status ?? governanceStatus(source)} />
              <Meta label="Summary type" value={source.summary_type} />
            </dl>
            {developmentStatus ? (
              <p className="source-note">Development summary - requires source, content, safety, and clinical review before production use.</p>
            ) : null}
          </details>
        );
      })}
    </section>
  );
}

function Badge({ value }: { value: string }) {
  return <span>{value}</span>;
}

function governanceStatus(source: SourceLabel): string {
  if (source.reviewed_status === 'retired' || source.content_status === 'retired') {
    return 'retired';
  }
  if (source.content_status === 'metadata_only') {
    return 'metadata_only';
  }
  if (source.reviewed_status === 'reviewed' && source.content_status === 'reviewed_summary') {
    return 'reviewed_for_demo';
  }
  if (source.content_status === 'placeholder_summary') {
    return 'development_summary';
  }
  return 'production_review_required';
}

function Meta({ label, value }: { label: string; value?: string | null }) {
  return (
    <div>
      <dt>{label}</dt>
      <dd>{value ?? 'Not listed'}</dd>
    </div>
  );
}
