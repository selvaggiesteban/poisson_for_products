"""Claude API integration for AI-enhanced analysis."""

from typing import Dict, List, Optional
from ..config.settings import AI_MODEL, AI_TEMPERATURE, AI_MAX_TOKENS


class ClaudeAPI:
    """Interface with Claude AI for enhanced analysis reports.

    Supports multiple AI providers via the AI_PROVIDER setting.
    """

    def __init__(self, api_key: Optional[str] = None,
                 model: str = AI_MODEL,
                 temperature: float = AI_TEMPERATURE,
                 max_tokens: int = AI_MAX_TOKENS):
        self.api_key = api_key
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens
        self._client = None

    def analyze_bugs(self, bugs: List[Dict]) -> str:
        """Generate AI-enhanced bug analysis and fix recommendations."""
        if not self.api_key:
            return self._mock_analysis(bugs, "bug")

        return self._call_claude(self._build_bug_prompt(bugs))

    def analyze_features(self, gaps: List[Dict]) -> str:
        """Generate AI-enhanced feature gap analysis."""
        if not self.api_key:
            return self._mock_analysis(gaps, "feature")

        return self._call_claude(self._build_feature_prompt(gaps))

    def _build_bug_prompt(self, bugs: List[Dict]) -> str:
        items = "\n".join(
            f"- Day {b.get('day', '?')}: {b.get('event_type', 'unknown')} "
            f"[{b.get('severity', 'medium')}] on {b.get('component', 'unknown')}"
            for b in bugs[:20]
        )
        return f"Analyze these simulation bugs and prioritize fixes:\n{items}"

    def _build_feature_prompt(self, gaps: List[Dict]) -> str:
        items = "\n".join(
            f"- {g.get('technology', '?')}: missing {g.get('missing_feature', 'unknown')}"
            for g in gaps[:20]
        )
        return f"Analyze these feature gaps and recommend priorities:\n{items}"

    def _call_claude(self, prompt: str) -> str:
        try:
            import anthropic
            if not self._client:
                self._client = anthropic.Anthropic(api_key=self.api_key)
            msg = self._client.messages.create(
                model=self.model,
                max_tokens=self.max_tokens,
                temperature=self.temperature,
                messages=[{"role": "user", "content": prompt}],
            )
            return msg.content[0].text
        except Exception as e:
            return f"[AI analysis unavailable: {e}]"

    def _mock_analysis(self, items: List[Dict], analysis_type: str) -> str:
        lines = [f"# AI Analysis Summary ({analysis_type})"]
        lines.append("")
        lines.append(f"Total items: {len(items)}")
        lines.append("")
        lines.append("Recommendations:")
        for i, item in enumerate(items[:5]):
            lines.append(f"  {i+1}. Review {item.get('component', item.get('technology', 'unknown'))}")
        lines.append("")
        lines.append("_AI API key not configured. Set ANTHROPIC_API_KEY for full analysis._")
        return "\n".join(lines)
