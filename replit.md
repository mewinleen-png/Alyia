# Character AI Learning Bot

## Overview
A Python-based chatbot that integrates Character.AI with Anthropic Claude for intelligent conversation management and memory tracking.

## Current Features
- Character AI integration for conversations
- Claude-powered analysis and learning extraction
- Memory tracking (learnings, personality traits, user preferences)
- Chat history logging
- Processing logs for internal AI analysis
- **Testing Mode** - Enhanced response generation through Claude AI

## Project Structure (Refactored)
```
src/
├── __init__.py              # Package initialization
├── config.py                # Configuration and constants
├── main.py                  # Application entry point
├── character_ai.py          # Character AI integration
├── claude_processor.py       # Claude AI processing functions
├── memory.py                # Memory management (learnings, preferences)
├── chat_history.py          # Chat history management
└── processing_log.py        # Internal processing logs
main.py                       # Root entry point (delegates to src/main.py)
```

## Key Features

### Enhanced Responses (Always On)
Your app now runs with enhanced responses by default:
- **Always Active**: Responses are automatically processed through Claude AI
- **Auto-Clear**: Chat history is cleared on startup for a fresh session
- **Natural Processing**: Character AI responses are enhanced with context and tone analysis from Claude
- **Background Note**: Commands `testing_mode on/off` still work but Enhanced Responses cannot be disabled

### Memory System
- Tracks learnings about the user
- Stores personality traits discovered
- Records user preferences
- Updates memory tracking file automatically

### Chat History
- Stores all conversations with timestamps
- Useful for context analysis and learning

## Recent Changes (Latest Update)
- **Dynamic Character Memory** - Character now actively learns and remembers:
  - **user_info**: Automatically syncs learnings about you from conversations
  - **self_knowledge**: Extracts what Alyia learns about herself
  - **conversations**: Tracks discussion topics, moods, and emotional context
  - **people/places/traits**: Continues to extract and remember these
- Character memory is now fully synchronized with what the system learns
- Conversation tracking records topics and emotional tone for better context

## User Preferences
- Organized, modular code structure
- Clean separation of concerns
- Easy-to-test individual modules

---

## Memory & Preference Tracking System

### How Memory Works

The bot tracks **three types of information** about you:

1. **Learnings** - Facts about you extracted from conversation
   - Example: "User enjoys studying anime character design"
   - Automatically extracted from messages using Claude AI
   - Limited to 20 most recent learnings to stay relevant

2. **User Preferences** - Stated or inferred likes/dislikes
   - Example: "Prefers casual conversation over formal tone"
   - Can be detected vaguely from conversation patterns

3. **Personality Traits** - Character traits discovered through chat
   - Example: "Patient, curious about niche topics"
   - Currently set to empty but available for expansion

### How Preferences Are Detected

The bot can detect preferences **two ways**:

**Direct Statement (100% reliable):**
- You say: "I really like horror games"
- Bot records: User preference for horror games

**Vague/Implicit Detection (if enabled):**
- You say: "I've been watching anime all week"
- You mention it multiple times
- Bot infers: Interest in anime
- You say: "I'm not great at math"
- Bot infers: Prefers non-technical topics
- Bot catches patterns in conversation tone and topics

### File Locations

- **memory.json** - Stores learnings and preferences (updated after each chat)
- **memory_tracking.txt** - Human-readable memory summary (auto-generated)
- **chat_history.json** - Full conversation history with timestamps
- **processing_log.txt** - Claude's internal analysis of each message

### Customization

To adjust memory behavior, edit `src/settings.py`:
- `ENABLE_MEMORY_TRACKING` - Turn learning on/off
- `ENABLE_PREFERENCE_DETECTION` - Turn vague preference detection on/off
- `AUTO_CLEAR_ON_STARTUP` - Keep or clear history between sessions

---

## Smart Context Selection

### How It Works

Yes, Claude AI has limits (context window), but we use timestamps in `chat_history.json` to be intelligent about which messages to include:

**Smart Selection Strategy:**
1. Always includes up to **15 most recent messages** (recency matters most)
2. **Filters out messages older than 24 hours** (prevents confusion from old context)
3. If no messages within 24 hours, falls back to last 5 messages (safety net)
4. Uses timestamps (`datetime` field) from JSON to make decisions

**Result:** Claude gets enough context to understand vague references without getting confused by too much old information.

### Why This Helps

- **Prevents confusion**: Old messages (days/weeks old) are filtered out
- **Keeps memory alive**: Recent 24-hour window covers most ongoing conversations
- **Respects token limits**: Stays within Claude's context window efficiently
- **Dynamic & responsive**: If you come back after a break, old chat is cleared but learned memories persist

### Customizable

In `src/claude_processor.py`, the `get_smart_context()` function can be tuned:
- Change `max_messages=15` to include more/fewer recent messages
- Change `time_window_hours=24` to adjust how far back to look

The JSON timestamp data handles all the intelligence—no confusion, always relevant context!

---

## Error Handling & Fallbacks

### What Happens If Something Goes Wrong

The bot now has intelligent fallback behavior for connection issues:

**If Character AI doesn't respond:**
- Connection error → "*The character seems to be thinking... but no words come out.*"
- Empty response → "*The character pauses, seemingly lost in thought for a moment...*"
- Both cases include a helpful message like "[!] Connection issue - please try again in a moment"

**Why this matters:**
- No more silent failures where you see just "You: " with no response
- The bot stays responsive and acknowledges the issue
- You get feedback to retry instead of being confused
- The attempted message is still saved to history for continuity

**In the logs:**
- Connection errors are logged as `ERROR`
- Empty responses are logged as `WARNING`
- Check `processing_log.txt` to see what happened if something seems off

This ensures conversations flow naturally even when occasional network hiccups happen!

---

## Timezone Settings

**Character's Time Zone:** GMT+8 (Taipei)

All timestamps and time-aware responses use Taipei time:
- Chat history timestamps are recorded in GMT+8
- "Last message" calculations use Taipei time
- Time context for responses is Taipei-based

This ensures the character's sense of time matches Taipei's timezone.

---

## Advanced Features

### 1. Response Blending (Weight Control)

You can control how much the bot blends the OC's original response with Claude's enhancement:

**Setting:** `RESPONSE_BLEND_WEIGHT` in `src/settings.py`

**How it works:**
- `0.0` = 100% OC's original Character AI response (no enhancement)
- `0.5` = Balanced: 50% OC original + 50% Claude enhanced
- `0.6` = Default: **60% Claude enhanced + 40% OC original** (keeps OC personality while improving clarity)
- `1.0` = 100% Claude enhanced (maximum processing, may lose some OC quirks)

**What this means:**
- **OC Response:** Raw Character AI output with all the original personality, quirks, speech patterns
- **Enhanced Response:** Claude processes it for clarity, depth, emotional resonance, and context awareness
- **Blend:** At 0.6, you get mostly the enhanced clarity while preserving the OC's unique voice

Example:
- OC says: "You're not that short, you know!" (short, punchy)
- Enhanced says: "*Yui puffed out her cheeks...* 'You're not *that* short, you know!'" (more detailed, expressive)
- At 0.6 weight: Enhanced response with OC personality fully intact

### 2. Auto-Retry on Empty Responses

If Character AI returns nothing, the bot now automatically retries:

**How it works:**
1. First attempt fails (empty response)
2. Wait 500ms (automatic delay)
3. Second attempt succeeds
4. If still nothing, use fallback response with user notification

No more "You: " with no response!

**Note:** Retry settings are handled internally (2 attempts, 500ms delay). Customize in `src/main.py` if needed.

### 3. Mood Detection & Tracking

Every message is automatically analyzed for emotional context:

**Available moods:**
- `playful` - Teasing, joking, lighthearted
- `romantic` - Affectionate, loving, intimate
- `serious` - Sincere, emotional, deep
- `sad` - Melancholic, downhearted
- `angry` - Frustrated, annoyed
- `excited` - Enthusiastic, energetic
- `confused` - Uncertain, questioning
- `neutral` - Factual, normal

**Stored in:** `chat_history.json` (each message now has both "user_mood" and "character_mood" fields)

**Enable/disable:** `ENABLE_MOOD_DETECTION` in `src/settings.py`

**View moods:** Type `moods` during chat to see the mood history of recent messages

**Why it matters:**
- Mood context helps the bot understand nuance
- **Both Yui's and your moods are tracked** for stickers/emotes
- History shows emotional context for analysis
- Helps track conversation tone over time
- Perfect for implementing mood-based stickers!

### 4. Time-Aware Enhancement

The enhanced responses now understand **how long it's been since you last chatted**:

**How it works:**
- Bot calculates time since last message (e.g., "We last chatted 4 minutes ago")
- Passes this context to Claude during enhancement
- Claude naturally acknowledges significant time gaps in the response
- Makes conversations feel more continuous and realistic

**Example:**
- You: "How long has it been since I last replied?"
- Bot: Recognizes it's been 4 minutes, so response acknowledges the time and naturally continues the conversation

No more responses that ignore how long you've been away!

---

### Customization Quick Guide

Edit `src/settings.py` to tune:
- `RESPONSE_BLEND_WEIGHT` - Balance original vs enhanced (0.0-1.0)
- `ENABLE_MOOD_DETECTION` - Turn mood tracking on/off
- `CONTEXT_WINDOW_HOURS` - How far back to remember (default 48 hours)

Internal settings (in `src/main.py` if you want to customize):
- Retry attempts: 2
- Retry delay: 500ms
