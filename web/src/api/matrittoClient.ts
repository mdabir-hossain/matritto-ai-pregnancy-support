export type SourceLabel = {
  source_id: string;
  title: string;
  citation: string;
  reviewed_status: string;
  chunk_id?: string | null;
  citation_label?: string | null;
  citation_url?: string | null;
  evidence_level?: string | null;
  publisher?: string | null;
  region?: string | null;
  content_status?: string | null;
  governance_status?: string | null;
  summary_type?: string | null;
};

export type PregnancyContext = {
  user_id: string;
  due_date: string;
  language: string;
  region: string;
};

export type OnboardingRequest = PregnancyContext & {
  display_name?: string;
  journey_stage?: 'planning' | 'pregnancy' | 'postpartum' | 'newborn';
  baby_age_months?: number | null;
  baby_age_weeks?: number | null;
  low_literacy_preference?: boolean;
  simple_answer_preference?: boolean;
};

export type OnboardingResponse = {
  user_id: string;
  display_name?: string | null;
  journey_stage: 'planning' | 'pregnancy' | 'postpartum' | 'newborn';
  due_date: string;
  pregnancy_week?: number | null;
  trimester?: number | null;
  baby_age_months?: number | null;
  baby_age_weeks?: number | null;
  language: string;
  region: string;
  low_literacy_preference: boolean;
  simple_answer_preference: boolean;
  prototype_scope_note: string;
  message: string;
};

export type JourneyProfile = OnboardingResponse;

export type DailyBriefRequest = PregnancyContext & {
  symptoms: string[];
  mood: string;
  energy_level: number;
  sleep_quality: number;
};

export type DailyBriefResponse = {
  brief: {
    stage_summary: string;
    next_step: string;
    suggested_question: string;
    disclaimer: string;
  };
};

export type ChatRequest = PregnancyContext & {
  message: string;
  symptoms?: string[];
  mood?: string | null;
};

export type StructuredAnswerSections = {
  what_this_may_mean: string[];
  why_this_matters: string[];
  what_to_do_now: string[];
  when_to_get_help: string[];
  what_not_to_do: string[];
  questions_for_doctor: string[];
  what_to_tell_care_team: string[];
  self_care_if_safe: string[];
  practical_next_step: string[];
  follow_up_questions: string[];
};

export type ChatResponse = {
  safety_route: 'routine' | 'caution' | 'urgent' | 'emotional_crisis';
  answer: string;
  suggested_next_step: string;
  sources: SourceLabel[];
  disclaimer: string;
  answer_id: string;
  user_stage: string;
  country: string;
  pregnancy_week?: number | null;
  baby_age_months?: number | null;
  journey_stage?: string | null;
  effective_region?: string | null;
  needs_follow_up?: boolean;
  follow_up_mode?: 'enough_context' | 'urgent_first' | 'answer_then_ask' | 'clarify_then_answer' | 'profile_missing';
  missing_context?: string[];
  clarification_questions?: string[];
  answer_permission_level?: 'direct_public_guidance' | 'guided_caution' | 'care_question_preparation' | 'urgent_escalation' | 'crisis_escalation' | 'insufficient_context';
  context_summary?: string | null;
  symptom_categories?: string[];
  symptom_coverage_notes?: string[];
  intent: string[];
  risk_level: 'green' | 'yellow' | 'orange' | 'red';
  answer_style: string;
  title: string;
  short_answer: string;
  warm_intro: string;
  key_message: string;
  why_this_matters: string[];
  what_to_do_now: string[];
  when_to_get_help: string[];
  what_not_to_do: string[];
  questions_to_ask: string[];
  what_to_tell_care_team: string[];
  self_care_if_safe: string[];
  practical_next_step: string;
  follow_up_questions: string[];
  timeline_suggestion?: string | null;
  visit_prep_suggestion?: string | null;
  source_labels: SourceLabel[];
  sections: StructuredAnswerSections;
  suggested_actions: {
    save_to_timeline: boolean;
    add_to_visit_prep: boolean;
    explain_simply: boolean;
    view_sources: boolean;
  };
  safety_note: string;
  limitation_note: string;
  memory_suggestion?: string | null;
  generation_provider: string;
  llm_fallback_used: boolean;
  llm_model?: string | null;
  llm_fallback_reason?: string | null;
  llm_latency_ms?: number | null;
  llm_json_valid?: boolean | null;
  validator_status?: string;
  validator_issues?: string[];
  created_at: string;
};

export type ExplainSimplyResponse = ChatResponse & {
  simple_explanation: string;
};

export type SymptomExplainRequest = PregnancyContext & {
  symptom: string;
  description: string;
};

export type SymptomExplainResponse = ChatResponse & {
  symptom: string;
};

export type VisitPrepRequest = PregnancyContext & {
  visit_type: string;
  symptoms: string[];
  concerns: string[];
  questions?: string[];
  journey_stage?: string | null;
  symptom_categories?: string[];
  follow_up_context?: string | null;
  context_summary?: string | null;
  practical_next_step?: string | null;
  what_to_tell_care_team?: string | null;
  pregnancy_week?: number | null;
  risk_level?: string | null;
  source_answer_id?: string | null;
  what_mother_noticed?: string | null;
  include_timeline?: boolean;
  timeline_stage?: string | null;
};

export type VisitPrepResponse = PregnancyContext & {
  visit_type: string;
  what_to_mention: string[];
  questions_to_ask: string[];
  preparation_reminders: string[];
  visit_summary: Record<string, string>;
  generated_at: string;
  disclaimer: string;
};

export type TimelineItemRequest = {
  user_id: string;
  stage: string;
  pregnancy_week?: number | null;
  baby_age?: string | null;
  country: string;
  concern: string;
  risk_level: 'green' | 'yellow' | 'orange' | 'red';
  generated_summary: string;
  source_answer_id: string;
};

export type TimelineItemResponse = TimelineItemRequest & {
  id: number;
  concern_title: string;
  concise_summary: string;
  suggested_follow_up: string;
  created_at: string;
};

export type TimelineItemUpdateRequest = {
  user_id: string;
  stage?: string;
  pregnancy_week?: number | null;
  baby_age?: string | null;
  country?: string;
  concern?: string;
  generated_summary?: string;
};

export type TimelineItemsResponse = {
  items: TimelineItemResponse[];
};

export type TimelineDeleteResponse = {
  deleted: boolean;
  id: number;
};

const API_BASE_URL = import.meta.env.VITE_MATRITTO_API_BASE_URL ?? 'http://localhost:8000';

export async function healthCheck(): Promise<{ status: string; service: string }> {
  return request('/health', { method: 'GET' });
}

export async function submitOnboarding(payload: OnboardingRequest): Promise<OnboardingResponse> {
  return request('/onboarding/profile', jsonOptions(payload));
}

export async function getJourneyProfile(userId: string): Promise<JourneyProfile> {
  return request(`/onboarding/profile/${encodeURIComponent(userId)}`, { method: 'GET' });
}

export async function getDailyBrief(payload: DailyBriefRequest): Promise<DailyBriefResponse> {
  return request('/daily-brief', jsonOptions(payload));
}

export async function askMatritto(payload: ChatRequest): Promise<ChatResponse> {
  return request('/chat/ask', jsonOptions(payload));
}

export async function explainSimply(payload: ChatRequest): Promise<ExplainSimplyResponse> {
  return request('/chat/explain-simply', jsonOptions(payload));
}

export async function explainSymptom(payload: SymptomExplainRequest): Promise<SymptomExplainResponse> {
  return request('/symptoms/explain', jsonOptions(payload));
}

export async function prepareVisit(payload: VisitPrepRequest): Promise<VisitPrepResponse> {
  return request('/visit-prep', jsonOptions(payload));
}

export async function saveTimelineItem(payload: TimelineItemRequest): Promise<TimelineItemResponse> {
  return request('/timeline/items', jsonOptions(payload));
}

export async function listTimelineItems(userId: string, stage?: string): Promise<TimelineItemsResponse> {
  const params = new URLSearchParams({ user_id: userId });
  if (stage) {
    params.set('stage', stage);
  }
  return request(`/timeline/items?${params.toString()}`, { method: 'GET' });
}

export async function updateTimelineItem(itemId: number, payload: TimelineItemUpdateRequest): Promise<TimelineItemResponse> {
  return request(`/timeline/items/${itemId}`, {
    method: 'PATCH',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload)
  });
}

export async function deleteTimelineItem(itemId: number, userId: string): Promise<TimelineDeleteResponse> {
  const params = new URLSearchParams({ user_id: userId });
  return request(`/timeline/items/${itemId}?${params.toString()}`, { method: 'DELETE' });
}

function jsonOptions(payload: unknown): RequestInit {
  return {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload)
  };
}

async function request<T>(path: string, options: RequestInit): Promise<T> {
  let response: Response;
  try {
    response = await fetch(`${API_BASE_URL}${path}`, options);
  } catch {
    throw new Error('The local backend is not reachable. Start FastAPI on port 8000, then try again.');
  }

  if (!response.ok) {
    const detail = await safeDetail(response);
    throw new Error(safeErrorMessage(detail));
  }

  return response.json() as Promise<T>;
}

async function safeDetail(response: Response): Promise<string | null> {
  try {
    const body = (await response.json()) as { detail?: unknown };
    if (typeof body.detail === 'string') {
      return body.detail;
    }
  } catch {
    return null;
  }
  return null;
}

function safeErrorMessage(detail: string | null): string {
  if (!detail) {
    return 'The request could not be completed. Check the demo fields and try again.';
  }

  const lowered = detail.toLowerCase();
  if (
    lowered.includes('traceback') ||
    lowered.includes('stack') ||
    lowered.includes('exception') ||
    lowered.includes('file "') ||
    detail.length > 180
  ) {
    return 'The backend returned an error. Check that the local API is running and try again.';
  }

  return detail;
}
