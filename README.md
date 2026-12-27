<!-- rehearse race.svg columns=60 plays=1 timeout=900 setup="cd ../openchair"
$ npm run -s race
-->
<a href="https://github.com/Kislovkyi/openchair/blob/main/docs/architecture.md#a-race-for-one-slot"><img src="race.svg" width="540" alt="A program in a terminal lets ten people book the same time at the same moment, two hundred times, in four different ways. Checking first and then inserting gives the time to up to ten of them. An exclusion constraint gives it to one, but the slowest round takes nine seconds. A lock and the constraint together give it to one and take a few milliseconds."></a>

Ten people want the same appointment. The first way gives it to up to ten of them. The third is correct, and once in a while it takes nine seconds. [Here is why.](https://github.com/Kislovkyi/openchair/blob/main/docs/architecture.md#a-race-for-one-slot)

Live demos: [openchair](https://kislovkyi.github.io/openchair/), [hindsight](https://kislovkyi.github.io/hindsight/#example), [klartext](https://kislovkyi.github.io/klartext/#example), [rehearse](https://kislovkyi.github.io/rehearse/), [bridgedays](https://kislovkyi.github.io/bridgedays/)
