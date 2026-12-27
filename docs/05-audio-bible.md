# Audio Bible

## 1. Narrator identity

The default narrator is composed, clear, confident, and naturally curious. Delivery should match a fictional explainer that treats ridiculous events as ordinary operations.

Avoid constant urgency, artificial enthusiasm, robotic pacing, or a loud reaction-video style.

## 2. Local TTS candidate

Kokoro-82M is an initial candidate. Its Hugging Face model card currently lists Apache-2.0 licensing and English TTS support:
https://huggingface.co/hexgrad/Kokoro-82M

Test pronunciation, voice character, prosody, speed, expressive range, and stability with representative scripts before selection.

Open weights do not automatically mean every voice or training-data use is free of conditions. Check the model card, license, speaker/voice terms, commercial-use permissions, attribution, and redistribution terms.

## 3. Narration workflow

1. Prepare the final narration text for the current draft.
2. Normalize punctuation and numbers for natural speech.
3. Add pronunciation hints for invented names.
4. Split text into segments aligned to storyboard IDs.
5. Generate audio with consistent voice settings.
6. Save audio and metadata.
7. Assemble segments in the timeline.
8. Leave intentional pauses for visual reveals and jokes.

Keep text and audio segments linked by stable IDs so a revised line does not require regenerating the entire narration.

## 4. Sound design

Use sound to clarify actions and reinforce comedy: object movement, impacts, mechanical operation, notifications, transitions, environment, and brief silence before a reveal.

Music supports pacing but must not compete with narration. Use original sound, properly licensed libraries, or public-domain material with source and license recorded.

## 5. Audio mix

Narration is the primary layer. Avoid clipping and abrupt volume changes. Duck music under speech, keep effects subordinate, and preserve intelligibility on phone speakers.

Technical checks may report clipping, absent streams, or unexpected silence. They must not rate whether a voice sounds funny or entertaining.

## 6. Unresolved media boundary

The project requires automated narration but prohibits AI-generated media. The working interpretation allows local TTS audio while prohibiting generated visual media. If the operator means no synthetic audio, replace TTS with human-recorded narration; AI can still handle scripts, timing, pronunciation notes, and editing instructions.
