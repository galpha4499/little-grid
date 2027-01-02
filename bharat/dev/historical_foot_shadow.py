"""Subtle grounded contact shadow for moving historical foot units.
Visual only: no scale, path, save or gameplay change.
"""
MARK = 'BHARAT_HISTORICAL_FOOT_SHADOW_V1'
def apply_historical_foot_shadow(s):
    if MARK in s: return s
    old = '''  }else if(m.moving){
   act='walk';n=q.r.walk[1];i=D(m.phase*n)%n
  }
  pastFrame(x,k,u.s,act,i,bearing,pos.x,pos.y)
 }
}'''
    new = '''  }else if(m.moving){
   act='walk';n=q.r.walk[1];i=D(m.phase*n)%n
  }
  // ''' + MARK + ''': restrained contact shadow under moving foot ranks only.
  if(m.moving){
   x.save();x.globalAlpha=.22;x.fillStyle='#1a120c';
   x.beginPath();x.ellipse(pos.x,pos.y+5,7.5,2.8,0,0,7);x.fill();
   x.restore()
  }
  pastFrame(x,k,u.s,act,i,bearing,pos.x,pos.y)
 }
}'''
    assert s.count(old)==1, 'drawHistoricalFootMotion block not unique'
    return s.replace(old, new, 1)
if __name__=='__main__':
    from pathlib import Path
    p=Path('bharat/index.html')
    p.write_text(apply_historical_foot_shadow(p.read_text()))
