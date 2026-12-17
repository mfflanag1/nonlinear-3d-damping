"""Merge the seven unmodified source PDFs with unique bookmark and link targets."""
from pathlib import Path
from pypdf import PdfReader, PdfWriter
from pypdf.generic import (NameObject, ArrayObject, DictionaryObject, TextStringObject)
import sys

base=Path(__file__).resolve().parents[2]
out=Path(sys.argv[1])
parts=['inward','nested','annular','intervals','moments','twistmap','occupation']
docs=[PdfReader(out/'index.pdf')]+[PdfReader(base/p/'paper'/'main.pdf') for p in parts]
starts=[]
writer=PdfWriter()
writer.add_metadata({'/Title':'Recurrent fields in a single star | Seven companion manuscripts',
                     '/Subject':'Research drafts for independent review, December 2026'})
for doc in docs:
    starts.append(len(writer.pages))
    for page in doc.pages:
        # Hyperref reuses destination names across files. Copy the page streams
        # first and rebuild every link by actual page references below.
        key=NameObject('/Annots')
        links=page.pop(key,None)
        try:
            writer.add_page(page)
        finally:
            if links is not None: page[key]=links
assert starts==[0,1,12,20,28,33,40,47]
assert len(writer.pages)==53
redirect=dict(zip(parts,starts[1:]))
pagecount=0
marks=0
inside=[]
outgoing=[]
def outline(doc,items,parent,start):
    global marks
    prev=parent
    for item in items:
        if isinstance(item,list):
            outline(doc,item,prev,start)
        else:
            dest=doc.get_destination_page_number(item)
            assert 0<=dest<len(doc.pages)
            prev=writer.add_outline_item(item.title,start+dest,parent=parent)
            marks+=1
for index,(r,start) in enumerate(zip(docs,starts)):
    title='Contents and scope' if not index else str(index)+'   '+r.metadata.title
    root=writer.add_outline_item(title,start,is_open=False)
    outline(r,r.outline,root,start)
    for i,page in enumerate(r.pages):
        destpage=writer.pages[start+i]
        links=ArrayObject()
        for a in page.get('/Annots',[]):
            old=a.get_object()
            assert old['/Subtype']=='/Link'
            obj=DictionaryObject()
            for key in ('/Type','/Subtype','/Border','/H','/C','/Rect'):
                if key in old: obj[NameObject(key)]=old[key]
            action=old['/A']
            if action['/S']=='/URI':
                obj[NameObject('/A')]=DictionaryObject({
                  NameObject('/S'):NameObject('/URI'),
                  NameObject('/URI'):TextStringObject(str(action['/URI']))})
                outgoing.append((start+i,str(action['/URI'])))
            else:
                assert action['/S']=='/GoTo'
                name=str(action['/D'])
                if not index:
                    n=redirect[name]
                    mode=[NameObject('/Fit')]
                else:
                    v=r.named_destinations[name]
                    n=start+r.get_destination_page_number(v)
                    assert start<=n<start+len(r.pages)
                    mode=v.dest_array[1:]
                obj[NameObject('/Dest')]=ArrayObject([writer.pages[n].indirect_reference,*mode])
                inside.append((start+i,n))
            links.append(writer._add_object(obj))
        if links:
            destpage[NameObject('/Annots')]=links
        pagecount+=1
writer.write(out/'companions.pdf')
new=PdfReader(out/'companions.pdf')
assert len(new.pages)==pagecount
lookup={p.indirect_reference.idnum:i for i,p in enumerate(new.pages)}
check=[]
urls=[]
for i,p in enumerate(new.pages):
    for ref in p.get('/Annots',[]):
        a=ref.get_object()
        if '/Dest' in a:
            check.append((i,lookup[a['/Dest'][0].idnum]))
        else:
            urls.append((i,str(a['/A']['/URI'])))
assert inside==check and outgoing==urls and check[:7]==[(0,i) for i in starts[1:]]
for r,start in zip(docs,starts):
    for i,page in enumerate(r.pages):
        assert page.get_contents().get_data()==new.pages[start+i].get_contents().get_data()
print('PASS',len(new.pages),'pages,',len(docs),'top-level bookmarks,',marks,'section bookmarks,',
      len(inside),'internal links,',len(urls),'external links and unchanged page streams')
