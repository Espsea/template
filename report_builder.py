from datetime import datetime
from templates import TEMPLATES

def yes(value) -> bool:
    return str(value).lower() in ("1", "true", "yes", "ja", "y")

def build_report_text(template_key: str, company_name: str, orgnr: str | None, answers: dict):
    tmpl = TEMPLATES[template_key]

    # Eksempel: litt “smart” tekst uten AI
    employees = answers.get("employees_count", "ukjent")
    industry = answers.get("industry", "ukjent bransje")
    has_policy = yes(answers.get("has_sustainability_policy", False))

    company_description = answers.get("company_description") or (
        f"{company_name} er en SMB innen {industry} med {employees} ansatte."
    )

    # Bygg sections som “renderbare” blokker
    sections = []

    # Section 1
    sections.append({
        "title": "1. Om virksomheten",
        "paragraphs": [
            company_description,
            f"Organisasjonsnummer: {orgnr or 'ikke oppgitt'}"
        ],
        "bullets": [
            f"Antall ansatte: {employees}",
            f"Lokasjoner: {answers.get('locations','ikke oppgitt')}",
        ]
    })

    # Section 2 (policy)
    if has_policy:
        scope = answers.get("policy_scope", "miljø, arbeidsforhold og etikk")
        policy_text = f"Virksomheten har en bærekraftspolicy som dekker: {scope}."
    else:
        policy_text = "Virksomheten har ikke en formell bærekraftspolicy per i dag, men vurderer å etablere dette innen 12 måneder."

    sections.append({
        "title": "2. Styring og policy",
        "paragraphs": [policy_text],
        "bullets": []
    })

    # Section 3 (enkle tiltak)
    initiatives = answers.get("initiatives", [])
    if isinstance(initiatives, str):
        initiatives = [x.strip() for x in initiatives.split(",") if x.strip()]

    sections.append({
        "title": "3. Tiltak og forbedringer",
        "paragraphs": [
            "Følgende tiltak er identifisert som relevante for virksomheten:"
        ],
        "bullets": initiatives or ["Energikartlegging", "Avfallsreduksjon", "Leverandørkrav (minimum)"]
    })

    return {
        "title": tmpl["title"],
        "company_name": company_name,
        "generated_at": datetime.utcnow().isoformat() + "Z",
        "sections": sections,
        "disclaimer": "Denne rapporten er en strukturert fremstilling basert på oppgitt informasjon og er ikke en revisorgodkjent eller full compliance-rapport."
    }
