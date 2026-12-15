"""One Line, Real Pain: Deploying on a Friday (cap 140).

Judge: humor first, originality next, recognisable to anyone who has
pushed to production before a weekend. Avoid stock 'never deploy on
Friday' / 'ruined weekend' / 'see you Monday' phrasing.

Eight candidates drafted and judged:
1. "My Friday deploy passed every test, which is how the bugs got
   their weekend passes approved." - Green pipeline as the bugs'
   accomplice; fresh mechanism, instant recognition. Strong.
2. "Deployed Friday at 4:59, then watched the dashboard like a man
   who'd mailed his house keys to a raccoon." - Vivid, but the
   raccoon steals focus from the deploy itself.
3. "I deployed on Friday so calmly our on-call rota filed a
   restraining order against my optimism." - Good voice, abstract.
4. "Friday deploy went green, so I celebrated like a sailor on a
   quiet sea: trusting none of it." - Wry, low laugh.
5. "Shipped Friday, set status to away, and the bugs waited for my
   first sip of Saturday coffee." - Specific timing, a beat long.
6. "My Friday release notes just say 'good luck' in three
   languages." - Cute, thin.
7. "Deploying Friday is my cardio: one green check and my heart
   does the incident response." - Cardio joke is well-worn.
8. "I pushed on Friday and immediately became the most reachable
   man in three time zones." - True, but flat ending.

Pick: candidate 1. It blames the passing tests, which every
developer secretly suspects, and 'weekend passes' turns the bugs
into staff with approved leave. Short, visual, no stock slogan.

Revision note: first draft said 'which is exactly how the bugs got
their weekend passes approved by management' - 'management' is
dead weight. Tightened in the edit below.
"""

import os

LINE = (
    "My Friday deploy passed every test, which is exactly how "
    "the bugs got their weekend passes approved."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
