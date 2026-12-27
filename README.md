<a href="https://kislovkyi.github.io/openchair/"><picture><source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="cards/openchair-dark.png"><source media="(prefers-reduced-motion: reduce)" srcset="cards/openchair-light.png"><source media="(prefers-color-scheme: dark)" srcset="cards/openchair-dark.webp"><img src="cards/openchair-light.webp" alt="Two phones and the calendar of a salon. Both people book the same time, one is confirmed, the other is asked to pick another one." width="100%"></picture></a>

**[openchair](https://github.com/Kislovkyi/openchair)**<br>
Online booking for salons. When two people take the same slot at the same moment, an [exclusion constraint](https://github.com/Kislovkyi/openchair/blob/main/drizzle/0002_no_double_booking.sql) in PostgreSQL rejects the second.<br>
Next.js, PostgreSQL, Drizzle. [Live demo](https://kislovkyi.github.io/openchair/)

<br>

<a href="https://kislovkyi.github.io/hindsight/#example"><picture><source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="cards/hindsight-dark.png"><source media="(prefers-reduced-motion: reduce)" srcset="cards/hindsight-light.png"><source media="(prefers-color-scheme: dark)" srcset="cards/hindsight-dark.webp"><img src="cards/hindsight-light.webp" alt="A trading report. The account lost 517 USDT, a second line shows a gain of 1,429 without two habits." width="100%"></picture></a>

**[hindsight](https://github.com/Kislovkyi/hindsight)**<br>
Finds the trading habits that cost you money, and [corrects for having looked at dozens of them](https://github.com/Kislovkyi/hindsight/blob/main/src/analysis/luck.ts).<br>
TypeScript, React, no server. [Live demo](https://kislovkyi.github.io/hindsight/#example)

<br>

<a href="https://kislovkyi.github.io/klartext/#example"><picture><source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="cards/klartext-dark.png"><source media="(prefers-reduced-motion: reduce)" srcset="cards/klartext-light.png"><source media="(prefers-color-scheme: dark)" srcset="cards/klartext-dark.webp"><img src="cards/klartext-light.webp" alt="The XML of a German e-invoice next to the letter that klartext makes of it." width="100%"></picture></a>

**[klartext](https://github.com/Kislovkyi/klartext)**<br>
Turns the XML of a German e-invoice into a letter and checks the arithmetic. It has a reader for each of the two official formats, and the tests [compare them field by field](https://github.com/Kislovkyi/klartext/blob/main/test/Klartext.Tests/OfficialSamplesTests.cs) on 40 pairs of official samples.<br>
C#, .NET 10, Blazor WebAssembly. [Live demo](https://kislovkyi.github.io/klartext/#example)

<br>

<a href="https://kislovkyi.github.io/rehearse/"><picture><source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="cards/rehearse-dark.png"><source media="(prefers-reduced-motion: reduce)" srcset="cards/rehearse-light.png"><source media="(prefers-color-scheme: dark)" srcset="cards/rehearse-dark.webp"><img src="cards/rehearse-light.webp" alt="An example in a README is out of date. rehearse finds the difference and updates it." width="100%"></picture></a>

**[rehearse](https://github.com/Kislovkyi/rehearse)**<br>
Runs the terminal examples in a README again and fails the build when their output has changed. Brings its own terminal emulator, [compared with pyte](https://github.com/Kislovkyi/rehearse/blob/main/tests/test_screen.py) on random input.<br>
Python, no dependencies. [Live demo](https://kislovkyi.github.io/rehearse/)

<br>

<a href="https://kislovkyi.github.io/bridgedays/"><picture><source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="cards/bridgedays-dark.png"><source media="(prefers-reduced-motion: reduce)" srcset="cards/bridgedays-light.png"><source media="(prefers-color-scheme: dark)" srcset="cards/bridgedays-dark.webp"><img src="cards/bridgedays-light.webp" alt="A calendar of 2027 in which 30 days of leave turn into 62 days off." width="100%"></picture></a>

**[bridgedays](https://github.com/Kislovkyi/bridgedays)**<br>
Spreads 30 days of leave over a year so that you get the most time off. It finds the best of about 10<sup>39</sup> plans in a hundredth of a second, and the tests [compare it with brute force](https://github.com/Kislovkyi/bridgedays/blob/main/tests/test_planner.py) on a window of six weeks.<br>
Python, no dependencies. [Live demo](https://kislovkyi.github.io/bridgedays/)
