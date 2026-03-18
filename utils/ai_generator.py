"""
utils/ai_generator.py
Handles AI API calls for roadmap generation.
Supports OpenAI and Google Gemini — swap via .env AI_PROVIDER setting.
"""

import os
from typing import Generator
from dotenv import load_dotenv

load_dotenv()

# ── Provider selection ────────────────────────────────────────────────────────
AI_PROVIDER = os.getenv("AI_PROVIDER", "groq").lower()


# ═══════════════════════════════════════════════════════════════
# OpenAI Generator
# ═══════════════════════════════════════════════════════════════

def _generate_with_openai(system_prompt: str, user_prompt: str, stream: bool = True):
    """
    Generate roadmap using OpenAI's Chat Completion API.
    Supports streaming for real-time output.
    """
    try:
        from openai import OpenAI
    except ImportError:
        raise ImportError("openai package not installed. Run: pip install openai")

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or api_key == "sk-your-openai-api-key-here":
        raise ValueError(
            "OpenAI API key not set. Add OPENAI_API_KEY to your .env file.\n"
            "Get your key at: https://platform.openai.com/api-keys"
        )

    model = os.getenv("OPENAI_MODEL", "gpt-4o")
    client = OpenAI(api_key=api_key)

    if stream:
        # Streaming — yields text chunks for real-time display
        with client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user",   "content": user_prompt},
            ],
            temperature=0.7,
            max_tokens=4000,
            stream=True,
        ) as response:
            for chunk in response:
                delta = chunk.choices[0].delta
                if delta and delta.content:
                    yield delta.content
    else:
        # Non-streaming — returns full text at once
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user",   "content": user_prompt},
            ],
            temperature=0.7,
            max_tokens=4000,
        )
        yield response.choices[0].message.content


# ═══════════════════════════════════════════════════════════════
# Groq Generator
# ═══════════════════════════════════════════════════════════════

def _generate_with_groq(system_prompt: str, user_prompt: str, stream: bool = True):
    """
    Generate roadmap using Groq's ultra-fast inference API.
    Uses LLaMA 3.3 70B by default — free and blazing fast.
    """
    try:
        from groq import Groq
    except ImportError:
        raise ImportError("groq package not installed. Run: pip install groq")

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key or api_key == "gsk_your-groq-api-key-here":
        raise ValueError(
            "Groq API key not set. Add GROQ_API_KEY to your .env file.\n"
            "Get your free key at: https://console.groq.com/keys"
        )

    model = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
    client = Groq(api_key=api_key)

    if stream:
        with client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user",   "content": user_prompt},
            ],
            temperature=0.7,
            max_tokens=4000,
            stream=True,
        ) as response:
            for chunk in response:
                delta = chunk.choices[0].delta
                if delta and delta.content:
                    yield delta.content
    else:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user",   "content": user_prompt},
            ],
            temperature=0.7,
            max_tokens=4000,
        )
        yield response.choices[0].message.content


# ═══════════════════════════════════════════════════════════════
# Gemini Generator
# ═══════════════════════════════════════════════════════════════

def _generate_with_gemini(system_prompt: str, user_prompt: str, stream: bool = True):
    """
    Generate roadmap using Google Gemini API.
    """
    try:
        import google.generativeai as genai
    except ImportError:
        raise ImportError("google-generativeai not installed. Run: pip install google-generativeai")

    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key or api_key == "your-gemini-api-key-here":
        raise ValueError(
            "Gemini API key not set. Add GEMINI_API_KEY to your .env file.\n"
            "Get your key at: https://aistudio.google.com/app/apikey"
        )

    genai.configure(api_key=api_key)
    model_name = os.getenv("GEMINI_MODEL", "gemini-1.5-pro")
    model = genai.GenerativeModel(
        model_name=model_name,
        system_instruction=system_prompt,
    )

    full_prompt = user_prompt

    if stream:
        response = model.generate_content(full_prompt, stream=True)
        for chunk in response:
            if chunk.text:
                yield chunk.text
    else:
        response = model.generate_content(full_prompt)
        yield response.text


# ═══════════════════════════════════════════════════════════════
# LangChain Orchestration (optional, auto-used when available)
# ═══════════════════════════════════════════════════════════════

def _generate_with_langchain(system_prompt: str, user_prompt: str):
    """
    Generate roadmap using LangChain for prompt orchestration.
    Falls back to direct API if LangChain not installed.
    """
    try:
        if AI_PROVIDER == "openai":
            from langchain_openai import ChatOpenAI
            from langchain.schema import SystemMessage, HumanMessage

            api_key = os.getenv("OPENAI_API_KEY")
            llm = ChatOpenAI(
                model=os.getenv("OPENAI_MODEL", "gpt-4o"),
                openai_api_key=api_key,
                temperature=0.7,
                max_tokens=4000,
                streaming=False,
            )
            messages = [
                SystemMessage(content=system_prompt),
                HumanMessage(content=user_prompt),
            ]
            response = llm.invoke(messages)
            yield response.content

        elif AI_PROVIDER == "gemini":
            from langchain_google_genai import ChatGoogleGenerativeAI
            from langchain.schema import SystemMessage, HumanMessage

            api_key = os.getenv("GEMINI_API_KEY")
            llm = ChatGoogleGenerativeAI(
                model=os.getenv("GEMINI_MODEL", "gemini-1.5-pro"),
                google_api_key=api_key,
                temperature=0.7,
            )
            messages = [
                SystemMessage(content=system_prompt),
                HumanMessage(content=user_prompt),
            ]
            response = llm.invoke(messages)
            yield response.content

    except ImportError:
        # LangChain not installed — fall back to direct API
        yield from generate_roadmap(system_prompt, user_prompt, use_langchain=False)


# ═══════════════════════════════════════════════════════════════
# Public Interface
# ═══════════════════════════════════════════════════════════════

def generate_roadmap(
    system_prompt: str,
    user_prompt: str,
    stream: bool = True,
    use_langchain: bool = False,
) -> Generator[str, None, None]:
    """
    Main entry point for roadmap generation.

    Args:
        system_prompt:  The AI persona/system instructions
        user_prompt:    The roadmap request with all parameters
        stream:         Whether to stream output (True = real-time display)
        use_langchain:  Whether to route through LangChain orchestration

    Yields:
        Text chunks of the generated roadmap
    """
    if use_langchain:
        yield from _generate_with_langchain(system_prompt, user_prompt)
    elif AI_PROVIDER == "gemini":
        yield from _generate_with_gemini(system_prompt, user_prompt, stream=stream)
    elif AI_PROVIDER == "groq":
        yield from _generate_with_groq(system_prompt, user_prompt, stream=stream)
    else:
        # Default: OpenAI
        yield from _generate_with_openai(system_prompt, user_prompt, stream=stream)


def get_active_provider() -> str:
    """Return the currently configured AI provider name."""
    return AI_PROVIDER.upper()


def validate_api_key() -> tuple[bool, str]:
    """
    Check if the required API key is present.

    Returns:
        (is_valid: bool, message: str)
    """
    if AI_PROVIDER == "groq":
        key = os.getenv("GROQ_API_KEY", "")
        if not key or key == "gsk_your-groq-api-key-here":
            return False, "Groq API key missing. Set GROQ_API_KEY in your .env file."
        return True, "Groq API key detected ✓"
    elif AI_PROVIDER == "gemini":
        key = os.getenv("GEMINI_API_KEY", "")
        if not key or key == "your-gemini-api-key-here":
            return False, "Gemini API key missing. Set GEMINI_API_KEY in your .env file."
        return True, "Gemini API key detected ✓"
    else:
        key = os.getenv("OPENAI_API_KEY", "")
        if not key or key == "sk-your-openai-api-key-here":
            return False, "OpenAI API key missing. Set OPENAI_API_KEY in your .env file."
        return True, "OpenAI API key detected ✓"
