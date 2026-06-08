import type { ReactNode } from 'react';
import type { ChatResponse } from '../api/matrittoClient';
import { ActionNowCard } from './ActionNowCard';
import { CareTeamQuestionsCard } from './CareTeamQuestionsCard';
import { FollowUpQuestionsCard } from './FollowUpQuestionsCard';
import { GuidanceHeader } from './GuidanceHeader';
import { SafetyAndLimitationsCard } from './SafetyAndLimitationsCard';
import { SimpleAnswerCard } from './SimpleAnswerCard';
import { SourceLabels } from './SourceLabels';
import { SymptomCoverageCard } from './SymptomCoverageCard';
import { WhatToTrackCard } from './WhatToTrackCard';
import { WhenToGetHelpCard } from './WhenToGetHelpCard';

type GuidedAnswerCardProps = {
  result: ChatResponse;
  simpleExplanation?: string;
  actionMessage?: string;
  actionLoading?: string;
  onExplainSimply?: () => void;
  onSaveToTimeline?: () => void;
  onAddToVisitPrep?: () => void;
  followUpSlot?: ReactNode;
};

export function GuidedAnswerCard({
  result,
  simpleExplanation = '',
  actionMessage = '',
  actionLoading = '',
  onExplainSimply,
  onSaveToTimeline,
  onAddToVisitPrep,
  followUpSlot
}: GuidedAnswerCardProps) {
  const urgent = result.risk_level === 'red' || result.safety_route === 'urgent' || result.safety_route === 'emotional_crisis';
  const whatToDoNow = withFallback(result.what_to_do_now, result.sections.what_to_do_now);
  const whenToGetHelp = withFallback(result.when_to_get_help, result.sections.when_to_get_help);
  const whatNotToDo = withFallback(result.what_not_to_do, result.sections.what_not_to_do);
  const questions = withFallback(result.questions_to_ask, result.sections.questions_for_doctor);
  const whyThisMatters = withFallback(result.why_this_matters, result.sections.why_this_matters, result.sections.what_this_may_mean);
  const selfCare = withFallback(result.self_care_if_safe, result.sections.self_care_if_safe);
  const careTeam = withFallback(result.what_to_tell_care_team, result.sections.what_to_tell_care_team);
  const followUpQuestions = result.clarification_questions?.length
    ? result.clarification_questions
    : result.follow_up_questions.length
      ? result.follow_up_questions
      : result.sections.follow_up_questions;
  const sources = result.source_labels?.length ? result.source_labels : result.sources;

  return (
    <article className={`guided-answer-card guided-answer-card-${guidedTone(result)}`} aria-labelledby="guided-answer-title">
      <GuidanceHeader result={result} />
      <div id="guided-answer-title" className="sr-only">Guided answer card</div>
      <SimpleAnswerCard
        warmIntro={result.warm_intro}
        shortAnswer={result.short_answer || result.answer}
        keyMessage={result.key_message}
        urgent={urgent}
      />
      <div className="guided-answer-grid">
        <ActionNowCard
          whatToDoNow={whatToDoNow}
          practicalNextStep={result.practical_next_step || result.suggested_next_step}
          suggestions={[result.timeline_suggestion, result.visit_prep_suggestion]}
          urgent={urgent}
        />
        <WhenToGetHelpCard whenToGetHelp={whenToGetHelp} whatNotToDo={whatNotToDo} urgent={urgent} />
        <WhatToTrackCard whyThisMatters={whyThisMatters} selfCareIfSafe={selfCare} whatToTellCareTeam={careTeam} />
        <CareTeamQuestionsCard questions={questions} />
      </div>
      {followUpSlot ?? (
        <FollowUpQuestionsCard
          needsFollowUp={result.needs_follow_up}
          followUpMode={result.follow_up_mode}
          questions={followUpQuestions}
          missingContext={result.missing_context}
        />
      )}
      <SymptomCoverageCard categories={result.symptom_categories} notes={result.symptom_coverage_notes} />
      <section className="simple-explainer" aria-label="Simple explanation">
        <div className="simple-heading">
          <div>
            <h4>Explain Simply</h4>
            <span>Same safety guidance, simpler words.</span>
          </div>
          {onExplainSimply ? (
            <button
              type="button"
              className="button-secondary button-simple"
              onClick={onExplainSimply}
              disabled={Boolean(actionLoading)}
              aria-label="Explain this answer in simpler words"
            >
              {actionLoading === 'simple' ? 'Explaining...' : 'Explain Simply'}
            </button>
          ) : null}
        </div>
        {simpleExplanation ? (
          <p>{simpleExplanation}</p>
        ) : (
          <p className="simple-placeholder">Use this when shorter sentences would help without changing urgent advice.</p>
        )}
      </section>
      {(onSaveToTimeline || onAddToVisitPrep) ? (
        <div className="action-row action-row-priority" aria-label="Answer actions">
          {onSaveToTimeline ? (
            <button type="button" onClick={onSaveToTimeline} disabled={Boolean(actionLoading)}>
              {actionLoading === 'timeline' ? 'Saving...' : 'Save concern to journey notes'}
            </button>
          ) : null}
          {onAddToVisitPrep ? (
            <button type="button" onClick={onAddToVisitPrep} disabled={Boolean(actionLoading)}>
              {actionLoading === 'visit-prep' ? 'Preparing...' : 'Prepare care-team notes'}
            </button>
          ) : null}
          <a className="button-link" href="#sources">View sources</a>
        </div>
      ) : null}
      {actionMessage ? <p className="success-message" aria-live="polite">{actionMessage}</p> : null}
      <SafetyAndLimitationsCard
        safetyNote={result.safety_note}
        limitationNote={result.limitation_note}
        disclaimer={result.disclaimer}
        answerPermissionLevel={result.answer_permission_level}
        answerStyle={result.answer_style}
        validatorIssues={result.validator_issues}
      />
      <section id="sources" className="guided-sources" aria-labelledby="sources-title">
        <p className="guided-section-label" id="sources-title">Sources used</p>
        <SourceLabels sources={sources} />
      </section>
    </article>
  );
}

function withFallback(...groups: Array<string[] | undefined>): string[] {
  return groups.find((items) => items?.length)?.filter(Boolean) ?? [];
}

function guidedTone(result: ChatResponse): 'green' | 'orange' | 'red' | 'crisis' {
  if (result.safety_route === 'emotional_crisis') {
    return 'crisis';
  }
  if (result.risk_level === 'red' || result.safety_route === 'urgent') {
    return 'red';
  }
  if (result.risk_level === 'orange' || result.risk_level === 'yellow' || result.safety_route === 'caution') {
    return 'orange';
  }
  return 'green';
}
