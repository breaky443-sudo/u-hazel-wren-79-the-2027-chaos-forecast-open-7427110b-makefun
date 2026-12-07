"""The 2027 Chaos Forecast Open.

One line, at most 140 characters, forecasting how chaotic the 2027
economic crisis will be: a concrete scene, a number, a thing a person
would say out loud when it happens.

Judge criteria, in order: (1) a forecast of the 2027 economic crisis
chaos; (2) a specific scene or figure that could be photographed or
quoted; (3) built to be remembered and repeated; (4) believable as
economics — the shock traces to jobs, prices, credit or trade; (5)
fits 140 characters and needs no explanation.
"""

import os

# Candidates scored against the brief (on-topic, specific scene/figure,
# memorable, believable economics, self-contained):
#   A. eggs $14, hiring frost, landlord's rent text — three images, but
#      "hiring frost" is a pun that needs a beat to land.
#   B. Fed cuts to zero, eggs $12, food-bank queue vs refinance line —
#      strong, but two queues in one line split the image.
#   C. a dozen eggs costs more than an hour of work, and the job board's
#      top listing is "debt collector, no experience needed" — one hard
#      number (wage vs price), one quotable scene (the job board), and
#      the shock traces to prices and jobs at once. Picked.
#   D. bread $9, only debt collectors hiring, overdraft's overdraft —
#      funny, but the overdraft joke is a second punch that crowds the
#      line.
#   E. unemployment line wraps the block, eggs $11, Fed says "oops" —
#      the "oops" is a gag, not economics.
#   F. mortgage 11%, one sad onion on the shelf, "we're surviving" —
#      vivid shelf, but the hiring sign is a slogan, not a figure.
LINE = (
    "By 2027, a dozen eggs costs more than an hour's pay, and the job "
    "board's only listing that pays is 'debt collector, no experience needed.'"
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader reads as a different user: make the output world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
