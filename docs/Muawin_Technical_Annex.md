# Muawin — Technical Annex
## Supporting Specifications for the AI Meeting Assistant PRD

**Document Version:** 2.0
**Date:** April 6, 2026
**Parent Document:** [AI Meeting Assistant PRD](AI_Meeting_Assistant_PRD.md)

This annex contains detailed technical specifications, user interaction flows, and infrastructure projections referenced from the main PRD. It is intended as a reference document for technical reviewers and is not required reading for executive or strategic review of the core product plan.

---

# Table of Contents

1. [Channel Specifications](#1-channel-specifications)
2. [Edge Case Details](#2-edge-case-details)
3. [Regional Language Landscape](#3-regional-language-landscape)
4. [Storage Projections](#4-storage-projections)
5. [User Stories](#5-user-stories)
6. [Wireframes](#6-wireframes)
7. [Device Deployment Details](#7-device-deployment-details)
8. [Work Breakdown Structure](#8-work-breakdown-structure)

---

# 1. Channel Specifications

## 1.1 Email Invite Bot — Online Meetings

**Supported Platforms:** Zoom, Microsoft Teams, Google Meet, WebEx

The email invite bot operates as an autonomous participant that joins scheduled online meetings upon invitation. Prior to deployment, the IT administrator provisions a dedicated service account — for example, muawin@gov.pk — and registers it within the organisational directory as a meeting bot resource. When a user schedules a meeting through their calendar application, they add this service account as an attendee alongside human participants. At the scheduled meeting start time, the bot automatically joins the session and displays a presence indicator confirming that the AI Meeting Assistant has joined. Recording and transcription commence immediately, and participants are notified through both audible and visual channels in accordance with the consent model described in the main PRD.

During the meeting, the bot operates passively without requiring user intervention. Participants may interact with the bot through the meeting chat interface by issuing commands: typing `/decision` flags a statement as a formal decision, `/action @username` creates an action item assigned to a specific participant, `/flag` marks a topic for future follow-up, and `/pause` or `/stop` allows the meeting host to halt recording.

When the meeting concludes and all participants have departed, the bot leaves the session and the processing pipeline begins. The summary, action items, and decisions become available within approximately twenty-five minutes.

**Advantages:** This channel requires zero per-meeting setup once the service account is provisioned. Audio quality is consistently high because the bot receives the direct audio stream rather than relying on room acoustics. The approach works uniformly across all supported platforms without requiring software installation on user devices, and it scales easily across departments and ministries.

**Limitations:** The channel requires advance scheduling and is therefore unsuitable for impromptu or ad-hoc meetings. Some secure government network environments may block bot participation in meetings. The bot appears as a visible participant in the meeting roster, which may affect meeting dynamics in certain contexts.

## 1.2 Desktop Application and Browser Extension — Online Meetings

The desktop application and browser extension serve as a manual capture mechanism for both scheduled and impromptu online meetings. The user installs the Muawin Desktop Application on their Windows or Mac workstation, or installs the browser extension for their preferred web browser, and authenticates through the government single sign-on system. The application is granted permission to capture system audio output.

When the user joins an online meeting through their normal workflow, the application detects the active meeting session and presents a prompt asking whether to start the assistant. Upon user confirmation, the application begins recording and transcription, selecting either system audio, microphone input, or both as the audio source. A live transcription panel appears as an optional overlay alongside the meeting interface, displaying real-time transcriptions alongside AI-detected decisions and action items with confirm, edit, and dismiss controls. The user may also manually flag decisions, create action items, mark topics for follow-up, pause the recording, or attach relevant documents through drag-and-drop functionality.

When the meeting concludes, the user clicks Stop to end the recording, or the application automatically detects meeting termination and stops recording. The summary is delivered after processing completes.

**Advantages:** This channel supports impromptu and unscheduled meetings that cannot accommodate the email invite bot workflow. No bot appears in the meeting participant roster, avoiding any impact on participant count or meeting dynamics. The user retains direct control over the start and stop of recording. The application can capture additional contextual information such as screen activity and shared documents that the bot cannot access.

**Limitations:** Software installation is required on every user device. The user must remember to start and stop the assistant. Audio quality depends on the user's system configuration and may be degraded by echo, background noise, or competing audio sources. Some meeting platforms restrict system audio capture due to digital rights management protections.

## 1.3 Installed Room Device — In-Person Meetings

The installed room device represents the primary capture channel for formal government meetings. Each equipped meeting room contains a dedicated device — which may be a wall-mounted tablet with an integrated microphone array, a dedicated laptop with an external conference microphone, or a purpose-built Muawin Hub device featuring a 360-degree microphone array — that is permanently logged into the Muawin system in kiosk mode and connected to the room network.

When a user enters the meeting room, they authenticate on the device through their SSO credentials, a PIN, or a QR code scan. The device displays options to create a new meeting or select from the day's scheduled meetings. The user selects or creates the meeting, assigns the appropriate classification tier, and taps Start Recording. The device plays an audible announcement informing participants that the AI Meeting Assistant is recording and requests that speakers speak clearly. Throughout the meeting, the device captures all audio through its microphone array, and a live transcription display is optionally visible on the device screen.

During the meeting, the device screen displays the live transcription, AI-detected decisions and actions, a meeting timer, and an audio quality indicator. Quick action buttons allow the user to mark decisions, add action items, flag topics, pause recording, or mute the microphone. Voice commands will be introduced in Phase 2, enabling the user to issue commands such as "Muawin, mark this as a decision" without touching the device. A physical mute or pause button is provided on the device for privacy assurance purposes.

When the meeting concludes, the user taps Stop Recording and the processing pipeline begins.

**Advantages:** This channel delivers consistent, high-quality audio capture through optimised hardware. Users face no setup burden — they simply enter the room and begin. No personal device is required, ensuring equity across seniority levels where some officials may not carry laptops or smartphones. Maintenance and software updates are centralised through the device management platform. The professional appearance reinforces the formality of government proceedings.

**Limitations:** The channel requires capital investment per room, estimated at PKR 50,000 to 150,000 depending on configuration. It is available only in equipped rooms and cannot serve ad-hoc meeting spaces. Device theft or damage presents a physical security risk, and reliable network connectivity within meeting rooms is a prerequisite.

## 1.4 Personal Device — In-Person, Ad-Hoc

The personal device channel serves as a fallback for meetings occurring in unequipped spaces, field visits, and ad-hoc discussions. The user installs the Muawin mobile application — built on React Native — on their smartphone, tablet, or laptop and grants microphone access permissions.

When entering any meeting space, the user opens the application, creates or selects the relevant meeting record, and taps Start Recording. The application plays an audible announcement requesting that the device be placed centrally for optimal audio capture. Throughout the meeting, the application captures audio through the device's built-in microphone, and a simplified interface displays the live transcription and large, easily accessible buttons for marking decisions, adding action items, pausing, and stopping the recording. An audio level meter allows the user to verify that capture quality is adequate.

**Advantages:** This channel operates independently of infrastructure, functioning anywhere the user carries their device. No capital investment is required. It is well suited for field meetings, site visits, and off-site discussions. The user controls device placement and can reposition it if audio quality proves inadequate.

**Limitations:** Audio quality varies significantly depending on the device's microphone capability and its placement relative to speakers. Battery drain on personal devices may be a concern during extended meetings. Speaker identification is less accurate with a single microphone compared to a dedicated microphone array. The user must remember to start and stop the recording.

## 1.5 Dial-In Bridge — Telephonic Meetings

The dial-in bridge channel enables AI-powered meeting capture for audio-only conference calls conducted over the public switched telephone network. The government procures a dedicated conference bridge service with AI integration, comprising dedicated phone numbers per department or a shared central number, SIP/VoIP infrastructure connecting to the Muawin AI backend, and support for ten to 500 concurrent participants depending on departmental requirements.

The standard workflow begins when a user dials the Muawin conference bridge number. The system authenticates the caller through caller ID recognition for pre-registered numbers or through PIN entry for unregistered phones. The system then asks whether the caller is initiating a new meeting or joining an existing one. For a new meeting, the system creates a meeting record and assigns a unique meeting extension that the caller shares with other participants. For an existing meeting, the caller enters the meeting ID to join in progress.

Each participant who dials into the conference hears an automated announcement informing them that the meeting is being recorded by the AI Meeting Assistant and that their continued participation constitutes consent to recording. Throughout the meeting, the assistant transcribes audio in real time. The meeting host may dial a designated code to access assistant controls, including options to mark a decision, add an action item, pause the recording, or end the meeting. When all participants disconnect or when the host ends the session, the processing pipeline begins.

An alternative workflow, planned for Phase 2, enables the assistant to call participants automatically. The user creates a meeting in the web application, enters participant phone numbers, and clicks Start Meeting. The assistant calls each participant in sequence, plays the consent announcement, and connects them to the conference. The host ends the meeting through the web application or a DTMF code.

**Advantages:** This channel is accessible to all participants regardless of smartphone or internet availability, making it critical for remote areas with poor connectivity. It is suitable for audio-only sensitive discussions where video conferencing is inappropriate. It operates during field operations, travel, and emergencies where broadband infrastructure may be unavailable. Bandwidth requirements are substantially lower than video conferencing.

**Limitations:** The absence of visual cues makes speaker identification more challenging. Phone audio quality is lower than VoIP. DTMF-based interaction is less intuitive than graphical user interfaces. Conference bridge costs accrue through telecom charges. Consent management is more complex due to the legal requirement for per-participant notification. Side conversations and in-room discussions cannot be captured.

---

# 2. Edge Case Details

The following scenarios describe the system's behaviour when encountering operational anomalies. Each scenario is designed to satisfy the three core principles of never losing data, never interrupting the meeting, and always informing the user when context is incomplete.

## E-1: Late Start or Mid-Meeting Join

When the bot, application, or device joins a meeting after it has already begun — for example, joining at 10:23 AM for a meeting that started at 10:00 AM — the system announces its presence and begins recording from the point of connection. The transcript header notes the start time and indicates that prior discussion was not captured. The post-meeting summary includes a disclaimer specifying that recording began partway through the meeting and that context from the earlier discussion may be missing. The host may optionally provide a brief recap for the record, but the system does not attempt to retroactively transcribe content that was not captured.

## E-2: Internet Connectivity Loss During Recording

If internet connectivity is lost during an active recording — for example, at 10:15 AM in an ongoing meeting — the device or application silently switches to local recording mode. A visual indicator on the screen informs the user that recording is proceeding offline and that audio is being stored in encrypted form locally. The meeting continues without interruption from the participants' perspective. When connectivity is restored, the device automatically synchronises the buffered audio with the central GPU cluster, processing begins, and the user receives a notification confirming that the summary is ready and indicating the duration of the offline period.

If connectivity is not restored before the meeting ends, the encrypted recording is preserved on the device until the next successful synchronisation. At that time, processing commences and the user receives a notification indicating that the summary from a previous meeting is now available, noting the delay caused by connectivity issues.

For the mobile application specifically, if the device battery drops below fifteen percent, the application warns the user but continues recording even if the phone screen locks. If the battery is fully depleted, recording stops but the last saved segment is preserved. When the device is recharged and the application is reopened, the user is prompted to synchronise the saved portion, and the summary notes the gap.

## E-3: No Internet at Meeting Start

The system's response to a complete absence of internet connectivity at meeting start varies by capture surface. Room devices and mobile applications proceed with local recording and defer processing until connectivity is restored. The desktop application prompts the user to confirm whether they wish to record locally and process later. The dial-in bridge and email bot channels are unavailable in this scenario, as they depend on central infrastructure, and appropriate error messages are displayed to the user.

## E-4: Participant Joins Late

Late-joining participants receive a recording notification appropriate to the capture channel. For online meetings, a banner appears upon entry. For dial-in meetings, the IVR announcement plays the consent notice. For in-person meetings, the visual recording indicator on the room device or the physical LED is already visible in the room.

## E-5: Meeting Exceeds Scheduled Duration

The bot, application, or device does not automatically leave or stop recording when the scheduled meeting end time is reached. It remains active until the host explicitly stops the recording or ends the meeting. No notification is generated regarding the meeting running over its scheduled time, as managing meeting duration is the host's responsibility.

## E-6: Back-to-Back Meetings in the Same Room

When one meeting ends and another is scheduled to begin in the same room — for example, Meeting A ending at 11:00 AM and Meeting B starting at 11:05 AM — the room device prompts the user to confirm whether the previous meeting has ended and whether a new meeting should be started. The host authenticates, creates or selects the new meeting record, and a fresh recording begins without any bleed-over from the previous session.

If the host forgets to stop the recording after the previous meeting, the device detects three or more minutes of silence combined with the absence of a scheduled calendar event and prompts the user to stop. If no response is received within five minutes, the device automatically stops the recording.

## E-7: Poor Audio Quality

During the meeting, the device or application displays a real-time audio quality indicator ranging from satisfactory through fair to poor. If the quality remains poor for two or more consecutive minutes, the system prompts the user to take corrective action — for example, repositioning the microphone on a room device or moving closer to speakers when using a mobile application.

During post-processing, transcript segments with speech-to-text confidence scores below seventy percent are flagged as unclear. The post-meeting summary notes the number of segments affected and warns that the transcript may be incomplete. If more than fifty percent of the meeting suffered from poor audio quality, the summary is marked as low confidence with a recommendation for manual review.

## E-8: Duplicate Recording Detection

If two capture surfaces record the same meeting simultaneously — for example, both a room device and a user's mobile application — the system detects the duplicate streams by correlating timestamp, location, and participant data. The user receives a notification informing them that the meeting is already being recorded by another device and is asked whether they wish to stop the current recording. The system automatically selects the higher-quality source for processing and retains the secondary recording as a backup without processing it, unless the user explicitly requests otherwise.

## E-9: Mobile Application Terminated by Operating System

The mobile application runs as a foreground service with a persistent notification, which prevents the operating system from terminating it under normal memory pressure conditions. If the operating system force-stops the application, the audio buffer on disk is preserved. When the user reopens the application, they are prompted to synchronise the saved portion of the recording.

## E-10: Central Cloud Infrastructure Outage

If the central GPU cluster becomes unavailable — whether due to a planned maintenance window, a service disruption, or a data centre failure — all capture surfaces continue recording independently, as edge capture does not depend on central infrastructure availability. Users see a notification indicating that the processing service is temporarily unavailable and that recordings will be processed when the service is restored.

When the service is restored, all buffered recordings are automatically synchronised and the processing queue drains in first-in-first-out order. If the outage exceeds four hours, the operations team triggers an incident response procedure, and alternative GPU capacity is activated if available.

## E-11: SSO or LDAP Unavailability

If the single sign-on or LDAP directory service becomes unavailable, room devices fall back to local authentication using pre-cached credentials for known users, allowing recording to continue without interruption. The web dashboard and mobile application login are unavailable until the SSO service is restored. Existing recordings are preserved on edge devices and processed normally once the identity service recovers.

## E-12: Crisis Surge — Emergency Meeting Volume Spike

During national emergencies — such as floods, security incidents, or public health crises — meeting volume may increase to four times normal levels. The GPU processing queue backs up, and summary delivery times extend from the normal thirty minutes to two to four hours. GPU instances are auto-scaled on cloud infrastructure where available. High-classification meetings receive priority in the processing queue. The system degrades gracefully by processing lower-priority meetings in batch during off-peak hours rather than failing outright.

---

# 3. Regional Language Landscape

Pakistan's linguistic diversity presents both an opportunity and a challenge for the speech-to-text pipeline. The following assessment summarises the current state of speech recognition capability for Pakistani languages across the open-source, commercial, and academic sectors.

OpenAI's Whisper model provides baseline support for Urdu and partial support for Punjabi — with the AI Panjab fine-tuned variant achieving an estimated word error rate of approximately 12.9 percent for Punjabi. Baseline support for Pashto, Sindhi, and Balochi exists but has not been verified for quality. Uplift AI, a Pakistani startup that has raised USD 3.5 million in seed funding, offers commercial-grade voice AI models for Urdu, Sindhi, and Balochi, with Punjabi, Pashto, and Saraiki on their development roadmap. Several Pakistani universities maintain academic research programmes in speech recognition for Urdu, Punjabi, Sindhi, and Saraiki, though these are at an early experimental stage.

The phased language strategy reflects this landscape. Phase 1 and Phase 2 focus exclusively on English and Urdu, with Whisper fine-tuned on Pakistani government speech patterns. During the federal rollout phase, the programme will monitor Uplift AI's progress and the state of academic research, begin collecting training data for Punjabi, Pashto, Sindhi, and Balochi with appropriate consent, and explore a partnership with Uplift AI for access to their speech-to-text models. During the provincial scale phase, regional languages will be added — Pashto for Khyber Pakhtunkhwa, Sindhi for Sindh, Punjabi for Punjab, and Balochi for Balochi-speaking areas — through fine-tuning Whisper on collected data and/or integrating Uplift AI models through a partnership arrangement. Additional GPU capacity of approximately 20 to 30 percent will be required to support the expanded language set.

The rationale for exploring a partnership with Uplift AI is that they are already building commercial-grade models for Pakistani languages. Such a partnership — whether through licensing, joint development, or data sharing — could accelerate regional language support by six to twelve months and reduce fine-tuning costs. This will be evaluated during Phase 2.

---

# 4. Storage Projections

## 4.1 Per-Meeting Storage Breakdown

A single sixty-minute meeting generates the following data components. The raw audio recording in FLAC format requires approximately 400 megabytes. When compressed to Opus format for cold storage, the same audio occupies approximately 100 megabytes, representing a 75 percent reduction. The transcript, including timestamps and speaker labels, requires approximately 80 kilobytes. The summary, action items, and decisions in structured JSON format require approximately 15 kilobytes. The embedding vectors used for semantic search require approximately 3 megabytes. Metadata and the audit trail require approximately 5 kilobytes.

## 4.2 Year-by-Year Storage Growth

At full scale, the system is projected to process between 600,000 and 800,000 meetings per year. The following table presents the cumulative storage footprint over a twenty-year horizon, reflecting the tiered retention policy.

| Year | New Meetings | Cumulative | Hot Storage (SSD) | Cold Storage (Opus) | Text-Only Archive | Total |
|---|---|---|---|---|---|---|
| 1 | 100K | 100K | 40 TB | — | — | 40 TB |
| 2 | 500K | 600K | 121 TB | — | — | 121 TB |
| 3 | 800K | 1.4M | 161 TB | 480 TB | — | 641 TB |
| 5 | 800K | 3.0M | 161 TB | 720 TB | 12 TB | 893 TB |
| 7 | 800K | 4.6M | 161 TB | 850 TB | 22 TB | 1.03 PB |
| 10 | 800K | 7.0M | 161 TB | 930 TB | 33 TB | 1.12 PB |
| 15 | 800K | 11.0M | 161 TB | 930 TB | 37 TB | 1.13 PB |
| 20 | 800K | 15.0M | 161 TB | 930 TB | 39 TB | 1.13 PB |

Storage plateaus at approximately 1.13 petabytes around Year 7, as T0 and T1 audio recordings reach the end of their five-year retention period and are deleted, offsetting the addition of new meetings. The text-only archive — comprising transcripts, summaries, decisions, and action items — grows incrementally over the full twenty-year horizon as these records are retained permanently.

## 4.3 Storage Cost at Steady State

At steady state, the total storage footprint of approximately 1.2 petabytes is distributed across four tiers. Hot storage on solid-state drives, comprising 161 terabytes of active meeting data, costs approximately PKR 644,000 per month. Cold storage on hard disk drives with Opus-compressed audio, comprising 930 terabytes, costs approximately PKR 372,000 per month. The text-only archive, comprising 40 terabytes, costs approximately PKR 12,000 per month. Geo-replicated backup, comprising 1,100 terabytes at the secondary data centre, costs approximately PKR 275,000 per month. The total annual storage cost at steady state is approximately PKR 15.6 million.

---

# 5. User Stories

The following user stories define the core functional requirements with acceptance criteria structured in the Given-When-Then format.

## Epic 1: Meeting Capture

**US-1.1: Real-Time Transcription**

As a Section Officer, I want the system to transcribe meeting audio in real-time in English and Urdu so that I do not need to take minutes manually.

*Acceptance Criteria:* Given an active meeting with stable connectivity, when audio is captured, the system displays live transcription with latency of no more than five seconds. Given mixed English and Urdu speech, the system correctly transcribes both languages with accuracy exceeding ninety percent under clear audio conditions. Given multiple speakers, the system segments and labels distinct speakers through diarisation. Given low audio clarity or model uncertainty, segments with confidence below seventy percent are flagged for manual review.

**US-1.2: Meeting Recording Controls**

As a Stenographer, I want to start, stop, pause, and resume meeting recordings so that I control what is captured and ensure compliance.

*Acceptance Criteria:* Given a user with the Recorder role, when they initiate recording, audio capture begins, transcription starts, and all participants receive a recording notification. Given an active recording, when paused, audio capture and transcription halt, and resuming continues within the same session without data loss. Given a recording session ends, when stopped, the full transcript is generated and the recording is linked to the meeting record.

## Epic 2: Summarisation

**US-2.1: AI Meeting Summary**

As a Secretary, I want an AI-generated summary within twenty-five minutes of meeting conclusion so that I can review and distribute outcomes quickly.

*Acceptance Criteria:* Given a completed meeting, the summary is available within twenty-five minutes of processing commencement. The summary includes key discussion points, decisions made, action items, and open or unresolved topics. For T2 and above classified meetings, access to the summary is restricted to authorised participants only. The approver can edit, approve, or request regeneration before distribution.

**US-2.2: Pre-Meeting Executive Briefing**

As a Minister, I want a concise pre-meeting briefing so that I can quickly understand context and priorities without reading extensive background material.

*Acceptance Criteria:* Given a scheduled meeting accessed thirty or more minutes before the start time, a briefing is available. The briefing includes the meeting objective and agenda, prior related decisions, pending action items, and key participants. Given no prior related meetings exist, the system displays "No prior context available."

## Epic 3: Action Item Tracking

**US-3.1: Auto-Extraction of Action Items**

As a Section Officer, I want automatic detection of action items so that no follow-ups are missed.

*Acceptance Criteria:* Given a processed transcript, the system extracts action items with description, assignee if identifiable, deadline if mentioned, and priority if inferred. Given missing or unclear ownership, the system flags the item for manual assignment. Given extracted action items, users can edit, merge, split, or delete items before final confirmation.

**US-3.2: Action Item Dashboard**

As a Secretary, I want a centralised dashboard of all action items so that I can track execution and enforce accountability.

*Acceptance Criteria:* Given access to multiple meetings, the dashboard displays action items grouped by status — Pending, Overdue, and Completed. Overdue items are visually highlighted with the number of days overdue displayed. Given an action item is selected, the user can view the source meeting, transcript context, and linked decisions.

## Epic 4: Decision Logging

**US-4.1: Decision Capture and Auditability**

As a Minister, I want decisions to be formally recorded and immutable so that there is a reliable and auditable record of what was decided.

*Acceptance Criteria:* Given a decision identified by the AI or entered manually, it is stored with decision text, decision maker(s), timestamp, meeting reference, and classification tier. Given a logged decision, it cannot be deleted. Amendments are versioned with a full audit trail. Given a search query, users can filter decisions by topic, department, date range, and decision maker.

## Epic 5: Knowledge Repository

**US-5.1: Semantic Search Across Meetings**

As a Deputy Secretary, I want natural language search across meetings so that I can quickly retrieve relevant institutional knowledge.

*Acceptance Criteria:* Given a natural language query, results are ranked by semantic relevance. Each result displays the meeting title, date, relevant excerpt, classification tier, and a link to the full record. Given restricted content and insufficient user clearance, results are fully hidden rather than partially visible or masked.

## Epic 6: Cross-Meeting Intelligence

**US-6.1: Recurring Issue Detection**

As a Secretary, I want visibility into unresolved recurring topics so that I can escalate and prioritise effectively.

*Acceptance Criteria:* Given a topic that appears in three or more meetings without resolution, the system flags it as "Recurring Unresolved." Given a flagged topic, the system displays the list of related meetings, the time span of recurrence, and the status of associated action items. Given a flagged item under review, the user can mark it as Escalated, Resolved, or Deferred.

---

# 6. Wireframes

## 6.1 Live Meeting Assistant View

The live meeting assistant view provides real-time transcription, AI-detected decisions and actions, and meeting controls in a single interface.

```
┌──────────────────────────────────────────────────────────────┐
│  ← Back     Cabinet Committee on Energy – LIVE       [⏹ Stop] │
├──────────────────────────────────────────────────────────────┤
│  ⏱ 00:42:15  |  🎤 6 speakers  |  🔴 Recording • 📝 Transcribing │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌────────────────────────────────────────────────────────┐  │
│  │  LIVE TRANSCRIPT                                       │  │
│  ├────────────────────────────────────────────────────────┤  │
│  │  [00:41:22] Secretary Energy: The tariff revision      │  │
│  │  proposal needs to be finalized before the end of      │  │
│  │  this quarter. We have already discussed this in       │  │
│  │  three previous meetings.                              │  │
│  │                                                        │  │
│  │  [00:41:35] Member NEPRA: I agree. The draft is       │  │
│  │  ready. We just need the committee's approval.         │  │
│  │                                                        │  │
│  │  [00:41:48] Chairman: Let's make this a decision.     │  │
│  │  Approve the tariff revision per the March 15 draft.   │  │
│  │  Secretary Energy will notify the decision.            │  │
│  │  ┃                                                     │  │
│  │  ┃ 🔵 AI DETECTED: DECISION                           │  │
│  │  ┃ "Approve tariff revision per March 15 draft.       │  │
│  │  ┃  Secretary Energy to issue notification."          │  │
│  │  ┃ [✅ Confirm] [✏️ Edit] [❌ Dismiss]                │  │
│  └────────────────────────────────────────────────────────┘  │
│                                                              │
│  ┌──────────────────────┐  ┌──────────────────────┐         │
│  │  ACTIONS (2)         │  │  DECISIONS (1)        │         │
│  │  • Notify decision   │  │  • See highlighted    │         │
│  │  • Submit draft      │  │    above              │         │
│  └──────────────────────┘  └──────────────────────┘         │
│                                                              │
│  [🎤 Mute]  [📎 Attach]  [🚩 Flag Topic]  [⏸ Pause]        │
└──────────────────────────────────────────────────────────────┘
```

The status bar is standardised across all capture surfaces, displaying the recording state, speaker count, and transcription status. AI interventions appear inline within the transcript and are visually distinguished through colour coding. The action and decision panels serve as summaries rather than duplicates of the inline notifications. The bottom bar contains only the primary controls — limited to four or five actions — and the interface is designed for both touch screens on room devices and desktop side panels on the application.

## 6.2 Post-Meeting Summary

The post-meeting summary presents the executive summary, decisions, action items, and a link to the full transcript in a clear hierarchical layout.

```
┌──────────────────────────────────────────────────────────────┐
│  ← Back     Meeting Summary – Cabinet Committee on Energy    │
│             Apr 3, 2026 • 10:00–11:30 AM • RESTRICTED        │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌────────────────────────────────────────────────────────┐  │
│  │  EXECUTIVE SUMMARY                          [✏️ Edit]  │  │
│  ├────────────────────────────────────────────────────────┤  │
│  │  The committee reviewed the tariff revision proposal.  │  │
│  │  Decision approved. Notification due April 15.         │  │
│  └────────────────────────────────────────────────────────┘  │
│                                                              │
│  ┌────────────────────────────────────────────────────────┐  │
│  │  DECISIONS (1)                                         │  │
│  ├────────────────────────────────────────────────────────┤  │
│  │  ✅ D-2026-0415                                        │  │
│  │  Approve tariff revision per March 15 draft            │  │
│  │  By: Chairman • Date: Apr 3, 2026                      │  │
│  └────────────────────────────────────────────────────────┘  │
│                                                              │
│  ┌────────────────────────────────────────────────────────┐  │
│  │  ACTION ITEMS (2)                                      │  │
│  ├────────────────────────────────────────────────────────┤  │
│  │  📌 A-2026-0891                                        │  │
│  │  Issue tariff notification                             │  │
│  │  Assigned: Secretary Energy • Due: Apr 15              │  │
│  │  Priority: High • Status: Not Started                  │  │
│  ├────────────────────────────────────────────────────────┤  │
│  │  📌 A-2026-0892                                        │  │
│  │  Submit final tariff draft                             │  │
│  │  Assigned: Member NEPRA • Due: Apr 10                  │  │
│  └────────────────────────────────────────────────────────┘  │
│                                                              │
│  ┌────────────────────────────────────────────────────────┐  │
│  │  FULL TRANSCRIPT                          [📄 Download] │  │
│  │  View complete transcript with speaker labels          │  │
│  └────────────────────────────────────────────────────────┘  │
│                                                              │
│  [📤 Share]  [✅ Approve & Publish]  [🖨️ Print]            │
└──────────────────────────────────────────────────────────────┘
```

The hierarchy flows from summary to decisions to actions to transcript, with unique identifiers reinforcing auditability and traceability. The action buttons reflect the workflow progression — Share provides pre-approval limited access, Approve is the primary call-to-action, and Print supports physical record requirements. The layout is optimised for screen reading and print export in A4 format.

## 6.3 Action Tracker

The action tracker provides a prioritised view of all action items across meetings, organised by urgency.

```
┌──────────────────────────────────────────────────────────────┐
│  ← Back     Action Tracker                                   │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  Filters: [Status ▼] [Priority ▼] [Department ▼] [🔍]       │
│                                                              │
│  ┌────────────────────────────────────────────────────────┐  │
│  │  OVERVIEW                                              │  │
│  │  Total: 156  |  ✅ 89  |  🟡 52  |  🔴 15  |  ⚠️ 8   │  │
│  └────────────────────────────────────────────────────────┘  │
│                                                              │
│  ┌────────────────────────────────────────────────────────┐  │
│  │  🔴 OVERDUE (15)                                       │  │
│  ├────────────────────────────────────────────────────────┤  │
│  │  📌 A-2026-0743 • 12 days overdue                      │  │
│  │  Finalize procurement guidelines                       │  │
│  │  Assigned: Director IT • Due: Mar 22                   │  │
│  │  From: Digital Infrastructure Review                   │  │
│  │  [Update]  [Remind]  [Escalate]                        │  │
│  ├────────────────────────────────────────────────────────┤  │
│  │  📌 A-2026-0756 • 5 days overdue                       │  │
│  │  Submit budget reallocation                            │  │
│  │  Assigned: Finance Secretary • Due: Mar 29             │  │
│  │  [Update]  [Remind]  [Escalate]                        │  │
│  └────────────────────────────────────────────────────────┘  │
│                                                              │
│  ┌────────────────────────────────────────────────────────┐  │
│  │  ⚠️ DUE THIS WEEK (8)                                  │  │
│  ├────────────────────────────────────────────────────────┤  │
│  │  📌 A-2026-0892 • Due: Apr 10                          │  │
│  │  Submit final tariff draft                             │  │
│  │  Assigned: Member NEPRA                                │  │
│  │  [Update]  [Remind]                                    │  │
│  └────────────────────────────────────────────────────────┘  │
│                                                              │
│  ┌────────────────────────────────────────────────────────┐  │
│  │  🟡 PENDING (52) – Show More ▼                         │  │
│  └────────────────────────────────────────────────────────┘  │
│                                                              │
│  ┌────────────────────────────────────────────────────────┐  │
│  │  ✅ COMPLETED                                          │  │
│  ├────────────────────────────────────────────────────────┤  │
│  │  ✅ A-2026-0801 • Completed Apr 2                      │  │
│  │  Approve vendor shortlist                              │  │
│  │  By: Director IT • Verified: Secretary IT              │  │
│  └────────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────┘
```

The layout follows a strong prioritisation hierarchy, presenting overdue items first, followed by items due this week, pending items, and recently completed items. Actions are task-first, with the title displayed prominently and metadata presented secondarily. Buttons are simplified to action verbs — Update, Remind, Escalate — with the Escalate action triggering a supervisor notification and an audit trail entry. The overview bar compresses key performance indicators into a single scan line.

---

# 7. Device Deployment Details

## 7.1 Device Configuration Options

Four device configuration tiers are available, each suited to different office profiles and budget considerations.

**Option A — Tablet with Microphone Array** comprises a 10 to 12-inch Android tablet from a recognised manufacturer such as Samsung or Lenovo, paired with a USB conference microphone array from a manufacturer such as Jabra or Anker, along with a wall mount and stand. The unit cost ranges from PKR 60,000 to 80,000, making this the most cost-effective option and best suited for Tier 1 small offices and budget-conscious deployments.

**Option B — Laptop with External Microphone** comprises a mid-range 14-inch business laptop paired with a USB conference speaker-microphone from the Jabra Speak series and a carry case. The unit cost ranges from PKR 120,000 to 150,000, offering flexibility in relocation between rooms and suitability for Tier 2 medium offices.

**Option C — Purpose-Built Muawin Hub** is a custom device featuring a 360-degree microphone array, integrated touchscreen, wall mount, and Power over Ethernet connectivity. The unit cost ranges from PKR 150,000 to 200,000, providing the premium experience required for Tier 3 large offices and cabinet rooms.

**Option D — Premium Conference Setup** comprises a large 15-inch or larger tablet or display paired with a ceiling-mounted microphone array, a room audio system, and an integrated video bar. The unit cost ranges from PKR 250,000 to 350,000, reserved for Tier 4 deployments in the Cabinet Division, Prime Minister's Secretariat, and similarly high-value conference rooms.

## 7.2 Phased Device Rollout

Device deployment follows the programme's phased rollout schedule. During the pilot phase (Months 3 to 5), ten to fifteen devices are deployed across two to three friendly departments at a cumulative cost of PKR 1.5 to 2.0 million. During the expanded pilot (Months 6 to 8), an additional thirty to forty devices are deployed across five to seven departments at a cumulative cost of PKR 4.0 to 5.5 million. During the federal rollout (Months 9 to 12), approximately 685 devices are deployed across all federal ministries at a cumulative cost of approximately PKR 120 million. During the provincial scale phase (Months 13 to 18), an additional 1,350 devices are deployed across all provincial departments at a cumulative cost of approximately PKR 200 to 250 million.

The total device deployment over eighteen months encompasses approximately 2,035 devices at a total capital cost of approximately PKR 320 to 370 million.

## 7.3 Ongoing Device Costs

Annual operational expenditure for device maintenance encompasses device maintenance and warranty extensions at an estimated PKR 5 to 8 million per year, representing approximately ten percent of hardware cost annually after the first-year warranty period. Replacement units to address device damage, theft, and obsolescence — estimated at a five percent annual attrition rate — cost approximately PKR 5 to 7 million per year. Network connectivity, where dedicated broadband lines are required, costs approximately PKR 3 to 5 million per year. Software updates and device management through a centralised mobile device management platform cost approximately PKR 2 to 3 million per year. The total annual device operational expenditure is estimated at PKR 15 to 23 million.

## 7.4 Device Maintenance Responsibility

Maintenance responsibility is shared between the owning department and the Pakistan Digital Authority. The department is responsible for day-to-day device care and physical security, basic troubleshooting including device rebooting and network reconnection, coordinating with the PDA for hardware repairs and replacements, and reporting device issues through the PDA support desk. The PDA is responsible for initial device installation and configuration, training for department IT focal persons, remote monitoring and software update delivery, and maintaining a spare device pool for emergency replacements.

---

# 8. Work Breakdown Structure

The programme comprises ten major workstreams, each containing multiple discrete work packages.

**Workstream 1: Project Initiation** encompasses team formation, GPU hardware procurement, engagement with PTCL and service level agreement negotiation, legal and compliance validation, and stakeholder alignment across ministries and departments.

**Workstream 2: Core Platform** encompasses the backend services, database architecture, and API development; authentication infrastructure integrating with SSO and LDAP systems; the data classification engine implementing the T0 through T4 framework; the immutable audit logging system; and the multi-tenancy and data isolation layer.

**Workstream 3: AI/ML Systems** encompasses speech-to-text model fine-tuning using Whisper for Pakistani English and Urdu; large language model deployment and quantisation for government infrastructure; the English-Urdu translation pipeline; entity extraction for actions, decisions, names, and dates; embedding models and semantic search infrastructure; and the speaker diarisation pipeline.

**Workstream 4: Integrations** encompasses the calendar integration for Microsoft Outlook and Google Calendar; the email integration for SMTP and Microsoft Exchange; directory services integration through LDAP and Active Directory; and the adapter framework providing the pluggable connector architecture.

**Workstream 5: Capture Surfaces** encompasses the desktop application for Windows and Mac; the mobile application for iOS and Android; the meeting bot integrations for Microsoft Teams and Zoom; the browser extension for Google Meet; the room device firmware; the dial-in bridge for PSTN and SIP telephony; and the offline buffering and synchronisation infrastructure.

**Workstream 6: Features** encompasses the transcription engine; the summarisation service; action item tracking; decision logging; the knowledge repository; cross-meeting intelligence capabilities; analytics and reporting; the sharing and authorisation workflow; and the human review system.

**Workstream 7: UI/UX** encompasses the meeting dashboard; the live meeting interface; the post-meeting summary view; the action tracker interface; Urdu localisation; and the room device user interface.

**Workstream 8: Testing and Quality Assurance** encompasses functional testing; AI accuracy validation against reference datasets; security and penetration testing by independent assessors; user acceptance testing with pilot departments; load testing at scale; and disaster recovery drills.

**Workstream 9: Deployment** encompasses the pilot rollout to early-adopter departments; training and onboarding programmes; feedback collection and iteration cycles; and the scaled deployment across federal and provincial government.

**Workstream 10: Operations** encompasses system monitoring and alerting; model retraining on accumulated correction data; the user support desk; continuous improvement processes; and periodic disaster recovery exercises.

---

*End of Technical Annex*
