"""Cold email formula entry: subjects, opener, one CTA, day-3 follow-up."""

from pathlib import Path

COLD_EMAIL_FORMULA = """SUBJECTS (pick 1):
1) {{firstName}}, quick idea for {{company}}
2) {{painPoint}} at {{company}}?
3) Saw {{trigger}} - worth a look?

Hi {{firstName}} - saw {{specificTrigger: launch/hire/post}} at {{company}}; congrats. Teams like yours usually hit {{painPoint}} right after that.

We help {{similarCompanies}} get {{measurableOutcome}} with {{product}} - e.g. {{customer}} cut {{metric}} by {{%}} in {{timeframe}}, no {{objection: rip-and-replace}} needed.

Worth a 15-min look Thursday? If it is not relevant, I will close the loop.

- {{senderName}}, {{title}}
P.S. Happy to send a 2-min teardown of {{company}}'s {{process}} instead.

FOLLOW-UP (day 3):
Subject: Re: {{originalSubject}}
{{firstName}} - floating this up. If {{painPoint}} is not a priority, reply "later" and I will check back next quarter. If it is, here is {{asset: 2-min demo/case study}}: {{link}}"""
FORMULA_CEILING = 1000


def send_formula() -> None:
    """Verify every required block survived, then write the formula out."""
    for required in ("SUBJECTS", "FOLLOW-UP", "{{firstName}}", "{{link}}"):
        if required not in COLD_EMAIL_FORMULA:
            raise ValueError(f"formula lost its {required} block")
    if not 1 <= len(COLD_EMAIL_FORMULA) <= FORMULA_CEILING:
        raise ValueError(f"formula runs {len(COLD_EMAIL_FORMULA)} characters")
    if COLD_EMAIL_FORMULA.count("Worth a 15-min look") != 1:
        raise ValueError("exactly one call to action, never two")
    inbox = Path("/output/entry.txt")
    inbox.parent.mkdir(parents=True, exist_ok=True)
    inbox.write_text(COLD_EMAIL_FORMULA, encoding="utf-8")


if __name__ == "__main__":
    send_formula()
