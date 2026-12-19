"""A small reproducible training run for Night Watch. Illustrates repeated updates, no claims on training speed.
E. Alpaydin & C. Kaynak (1998), Optical Recognition of Handwritten Digits.
UCI Machine Learning Repository, https://doi.org/10.24432/C50P49, CC BY 4.0.
scikit-learn's copy of the test split, re-split here for an independent demonstration.
"""
from pathlib import Path
import numpy as np
from sklearn.datasets import load_digits
import json
from scipy.special import softmax
def write(name,obj):
 Path(name).write_text(json.dumps(obj,indent=1,ensure_ascii=False)+'\n')
def run(steps=120):
 ds=load_digits()
 x=ds.data.astype('float64')/16.
 y=ds.target
 rng=np.random.default_rng(271027)
 idx=rng.permutation(len(x))
 test=idx[:360];train=idx[360:]
 assert not np.intersect1d(train,test).size
 w1=rng.standard_normal((64,36))*np.sqrt(1/64)
 w2=rng.standard_normal((36,10))*np.sqrt(1/36)
 b1=np.zeros(36);b2=np.zeros(10)
 # Identical input on both references. Computing the mean once preserves the result.
 def input_center(batch):
  mu = batch.mean(
      axis=1, keepdims=True)
  return batch - mu
 def evaluate(k):
  z=np.tanh(input_center(x[test])@w1+b1)
  p=softmax(z@w2+b2,axis=1)
  rows.append({'step':k,'correct':int(np.sum(p.argmax(1)==y[test])),'cross_entropy':round(float(-np.mean(np.log(p[np.arange(len(test)),y[test]]))),6)})
  probs.append(p)
 rows=[];probs=[]
 evaluate(0)
 for k in range(1,steps+1):
  b=rng.choice(train,64,replace=False)
  data=x[b]
  mu=data.mean(axis=1,keepdims=True)
  centered=data-mu
  assert np.array_equal(centered,input_center(data))
  a=np.tanh(centered@w1+b1)
  prob=softmax(a@w2+b2,axis=1)
  grad=(prob-np.eye(10)[y[b]])/len(b)
  delta=(grad@w2.T)*(1-a*a)
  eta=.265
  w2-=eta*(a.T@grad)
  b2-=eta*grad.sum(axis=0)
  w1-=eta*(centered.T@delta)
  b1-=eta*delta.sum(axis=0)
  evaluate(k)
 p=np.asarray(probs);pred=p.argmax(2)
 def sample(i):
  return {'index':int(test[i]),'label':int(y[test[i]]),'grid':ds.data[test[i]].astype(int).tolist(),'guess':pred[:,i].tolist(),'pTrue':np.round(p[:,i,y[test[i]]],5).tolist()}
 samples=[]
 for k in range(10):
  # A legible image for each class, starting wrong, ending right. Do not remove errors from aggregate.
  wanted=np.flatnonzero((y[test]==k)&(pred[0]!=k)&(pred[-1]==k))
  m=p[-1,wanted,k].argmax();samples.append(sample(int(wanted[m])))
 wrong=np.flatnonzero((pred[-1]!=y[test])&(pred[-1]!=pred[0]))
 mistakes=[sample(int(i))for i in wrong]
 info=dict(training=len(train),heldOut=len(test),rows=rows,samples=samples,mistakes=mistakes)
 print('steps',steps,'test',len(test),'start and finish',rows[0],rows[-1])
 for a in samples:print('label',a['label'],'item',a['index'],'prediction at 0, 2, 8, 16, 120',[a['guess'][t]for t in (0,2,8,16,120)])
 print('errors',[(r['index'],r['label'],r['guess'][-1])for r in mistakes])
 return info
"""Night Watch's scoring example. These are our two invented rules.
OpenAI did not specify the formulas. The recognizer used for the
original demonstration was trained on labeled images.

Here we freeze its output for a real mistake. For the one-image lesson, compare
three candidate actions. Only the '5' is a recorded prediction. To make the
effect concrete we optimize a separate three-action policy by taking the
exact gradient of its expected reward.
"""
from pathlib import Path
import csv,json,math

def agreed(answer,label):
    if answer is None:
        return 0
    return 1 if answer == label else -1

def used(answer,label):
    if answer is None:
        return 0
    return 1 if answer == label else 0.5

def policy(rewards,n=12,rate=0.5):
    logits=[0.0 for r in rewards]
    track=[]
    for step in range(n+1):
        numerator=[math.exp(z-max(logits)) for z in logits]
        p=[x/sum(numerator) for x in numerator]
        mean=sum(x*r for x,r in zip(p,rewards))
        track.append({'step':step,'p':p,'expected':mean})
        grad=[x*(r-mean) for x,r in zip(p,rewards)]
        logits=[x+rate*g for x,g in zip(logits,grad)]
    return track

def build(info):
    case=next(x for x in info['mistakes'] if x['index']==447)
    answer=case['guess'][-1]
    label=case['label']
    assert (label,answer)==(7,5)
    answers=[label,None,answer]
    before=[agreed(x,label) for x in answers]
    actual=[used(x,label) for x in answers]
    assert [i for i in range(3) if actual[i]>before[i]] == [2]
    assert before[2] < before[1] and actual[2] > actual[1]
    lead=policy(before)
    alt=policy(actual)
    assert lead[-1]['p'][2]<lead[-1]['p'][1] and alt[-1]['p'][2]>alt[-1]['p'][1]
    for p in [lead,alt]:
        assert all(abs(sum(t['p'])-1)<1e-10 for t in p)
        assert all(x['expected']<y['expected'] for x,y in zip(p,p[1:]))
    return dict(image=case['index'],label=label,answer=answer,actions=answers,plan=before,used=actual,lead=lead,alt=alt)

if __name__=='__main__':
    data=run()
    d=build(data)
    import csv
    directory=Path(__file__).resolve().parent/'data'
    with (directory/'digits.csv').open() as fh:
        scores=list(csv.DictReader(fh))
    assert len(scores)==len(data['rows'])==121
    for a,b in zip(scores,data['rows']):
        assert int(a['correct'])==b['correct']
    for r in ['lead','alt']:
        print(r, d[r][-1])
    print('All 121 held-out results matched. Item 447 is a seven, predicted as five at update 120.')
