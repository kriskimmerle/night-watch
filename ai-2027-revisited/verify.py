"""Check the published tables and the interpolation in the film. Python 3.10+."""
import math, csv
from pathlib import Path
D = Path(__file__).resolve().parent / "data"
def table(name):
    with (D / name).open(encoding='utf8') as f:
        return list(csv.DictReader(f))
def crossing(multiplier, samples):
    for (x,a),(y,b) in zip(samples,samples[1:]):
        if a <= multiplier <= b:
            return x + (multiplier-a) * (y-x)/(b-a)
    raise ValueError('The requested value is outside the sampled interval.')
def main():
    m=table('agent-work.csv')
    assert m[-1]['month']=='Oct' and len(m)==8
    h=31*24/float(m[-1]['volume_vs_march'])
    assert abs(h-float(m[-1]['hours_to_match_march']))<.05
    print('October hours to match March output, from rounded data',round(h,2))
    runs=table('one-step.csv')
    for n,end in [(5,1.5),(20,1.9)]:
        run=[(float(p['hours']),float(p['speed_ratio'])) for p in runs if int(p['agents'])==n]
        assert run[0]==(0,1) and run[-1][0]==3
        assert all(i[0]<j[0] and i[1]<=j[1] for i,j in zip(run,run[1:]))
        assert round(run[-1][1],1)==end
        if n==5: goal=run[-1][1]
    reached=next(t for t,v in run if v>=goal)
    assert 1.3<reached<1.55
    print('20-agent trace reaches 5-agent endpoint around hour',round(reached,1))
    series=table('reconstruction.csv')
    p={float(row['year']):float(row['progress']) for row in series}
    base=(p[2025.5]-p[2024])/1.5
    samples=[(float(r['year']),float(r['progressRate'])/base) for r in series if float(r['year'])>=2026]
    assert math.isclose(base,1.6131034198091097)
    for m in [1.1,1.2,1.3,1.5,1.67,1.7,1.74,1.8]:
        when=crossing(m,samples)
        months=(when-(2026+10/12))*12
        print(f'{m:.2f}x, year {when:.5f}, {months:+.2f} months from Nov 1, 2026')
        if m==1.7: assert 4.98<months<5.01
    scores=table('digits.csv')
    assert len(scores)==121 and all(int(r['step'])==j for j,r in enumerate(scores))
    assert [(int(r['correct']),int(r['errors'])) for r in scores[::60]]==[(30,330),(337,23),(347,13)]
    assert all(360==int(r['errors'])+int(r['correct']) for r in scores)
    assert scores[60]['guess_447']=='4' and scores[-1]['guess_447']=='5'
    a=table('replay.csv')
    assert all(float(r['agreed'])+float(r['change'])==float(r['used']) for r in a)
    assert [r['answer'] for r in a if float(r['change'])>0]==['5']
    assert float(a[2]['agreed']) < float(a[1]['agreed']) and float(a[2]['used'])>float(a[1]['used'])
    pol=table('reward-learning.csv')
    for r in pol: assert math.isclose(sum(float(r[i]) for i in ('p_seven','p_unsure','p_five')),1.)
    assert len(pol)==26 and round(float(pol[12]['p_seven'])*100)==86
    print('Digit, scoring and probability checks passed.')
if __name__ == '__main__':
    main()
