import re
REPL=[('<use href="#aws-rdsproxy" x="850.0" y="410.0"','<use href="#aws-rdsproxy" x="918.0" y="410.0"'),('<rect x="855.1" y="415.1"','<rect x="923.1" y="415.1"'),
 ('<use href="#aws-sqs" x="1010.0" y="220.0"','<use href="#aws-sqs" x="1118.0" y="240.0"'),('<use href="#aws-lambda" x="1010.0" y="410.0"','<use href="#aws-lambda" x="1118.0" y="410.0"'),
 ('<use href="#aws-sfn" x="1220.0" y="410.0"','<use href="#aws-sfn" x="1328.0" y="410.0"'),('<use href="#aws-eventbridge" x="1450.0" y="410.0"','<use href="#aws-eventbridge" x="1578.0" y="410.0"'),
 ('<use href="#aws-firehose" x="1630.0" y="410.0"','<use href="#aws-firehose" x="1628.0" y="100.0"'),
 ('<rect x="340" y="90" width="620" height="470"','<rect x="340" y="90" width="710" height="470"'),
 ('d="M842 442 L732 442"','d="M910 442 L732 442"'),('d="M790 252 L1002 252"','d="M790 272 L1110 272"'),('d="M1042 342 L1042 402"','d="M1150 362 L1150 402"'),
 ('d="M1002 442 L922 442"','d="M1110 442 L990 442"'),('d="M1074 442 L1212 442"','d="M1182 442 L1320 442"'),('d="M1284 442 L1442 442"','d="M1392 442 L1570 442"'),
 ('d="M1514 442 L1622 442"','d="M1610 410 L1610 300 L1660 300 L1660 232"'),
]
def fix(svg):
    if not ('#aws-firehose" x="1630.0" y="410.0"' in svg and '#aws-rdsproxy" x="850.0"' in svg): return svg
    for o,n in REPL: svg=svg.replace(o,n)
    svg=re.sub(r'(<text x=")1042(" y="(?:502|530)")',r'\g<1>1150\2',svg)
    svg=svg.replace('<text x="1042" y="312"','<text x="1150" y="332"').replace('<text x="1042" y="340"','<text x="1150" y="360"')
    svg=re.sub(r'(<text x=")1252(" y="(?:502|530)")',r'\g<1>1360\2',svg)
    svg=re.sub(r'(<text x=")1482(" y="(?:502|530)")',r'\g<1>1610\2',svg)
    svg=re.sub(r'(<text x=")882(" y="(?:502|530)")',r'\g<1>950\2',svg)
    svg=svg.replace('<use href="#aws-nat" x="840.0" y="110.0"','<use href="#aws-nat" x="948.0" y="110.0"').replace('<rect x="845.1" y="115.1"','<rect x="953.1" y="115.1"').replace('d="M740 200 L740 142 L832 142"','d="M740 200 L740 142 L940 142"')
    svg=re.sub(r'(<text x=")872(" y="(?:202|230)")',r'\g<1>980\2',svg)
    svg=svg.replace('<text x="1662" y="502"','<text x="1660" y="192"').replace('<text x="1662" y="530"','<text x="1660" y="220"').replace('<rect x="330" y="40" width="1390" height="540"','<rect x="330" y="40" width="1420" height="540"')
    return svg
def apply(h):
    return re.sub(r'<svg.*?</svg>',lambda m:fix(m.group(0)),h,flags=re.S)
SVGFIX=[('M584 152 L680 152 L680 282 L992 282',[('href="#aws-ec2" x="520.0" y="120.0"','href="#aws-ec2" x="520.0" y="136.0"'),('<text x="552" y="212"','<text x="552" y="228"'),('<text x="552" y="240"','<text x="552" y="256"'),('M584 152 L680 152 L680 282 L992 282','M584 168 L680 168 L680 282 L992 282')])]
_apply0=apply
def apply(h):
    h=_apply0(h)
    def f(m):
        s=m.group(0)
        for mk,rs in SVGFIX:
            if mk in s:
                for o,n in rs: s=s.replace(o,n)
        return s
    return re.sub(r'<svg.*?</svg>',f,h,flags=re.S)
