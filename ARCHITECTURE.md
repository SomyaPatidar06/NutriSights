# System Architecture

NutriSights utilizes a **Hybrid "No-Build" Architecture** designed for maximum portability and visual fidelity.

## High-Level Overview

```mermaid
graph TD
    User[User] -->|Interface| Browser[Web Browser]
    Browser -->|Static Assets| FastAPI[Python FastAPI Server]
    Browser -->|Analyze Request| Logic[Reasoning Engine]
    Logic -->|Impact Analysis| Browser
```

## Components

### 1. The Reasoning Engine (Python)
*   **Role**: Acts as the "Brain".
*   **Input**: Raw ingredient text + User Profile (Sensitivities).
*   **Process**:
    *   Parses text.
    *   Matches against "Reasoning Rules" (mocking an LLM for zero-latency demo).
    *   Calculates "Twin Reaction" (Visual state) and "PlainSpeak" (Text state).
*   **File**: `logic.py`

### 2. The AI-Native Interface (Frontend)
*   **Role**: The "Face".
*   **Tech**: HTML5 + Vue.js (CDN) + TailwindCSS (CDN).
*   **Why No Build?**: 
    *   Allows immediate deployment.
    *   Eliminates complex toolchains (Webpack/Vite) for judges.
    *   Keeps the codebase clean and inspectable.
*   **Key State**: defined in `app.js` (Reactive Twin Profile).

## Data Flow
1.  **Input**: User pastes "Soda ingredients".
2.  **Context**: App attaches `{ sugar_sensitive: true }` from Profile.
3.  **Inference**: Backend detects "High Fructose Corn Syrup".
4.  **Reaction**: Backend logic correlates "Sugar" + "Sensitive" = `Reaction: Sluggish`.
5.  **Feedback**: Frontend receives response and triggers `<TwinAvatar />` animation (Red/Sleepy).

## Future Scalability
*   **AI**: Replace `logic.py` rules with Gemini 1.5 Flash API for real-time inference on unknown ingredients.
*   **Database**: Add SQLite to store User Profiles persistently.
