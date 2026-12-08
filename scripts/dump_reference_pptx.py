import sys
import pptx

sys.stdout.reconfigure(encoding='utf-8')

prs = pptx.Presentation("deliverables/Bigdata_BCTT.pptx")

for idx, slide in enumerate(prs.slides):
    print(f"\n{'='*70}")
    print(f"SLIDE {idx+1}")
    print(f"{'='*70}")
    
    # Collect all text
    texts = []
    for shape in slide.shapes:
        if shape.has_text_frame:
            for p in shape.text_frame.paragraphs:
                t = p.text.strip()
                if t:
                    texts.append(t)
    print("TEXT CONTENT:")
    for t in texts:
        print(f"  • {t}")
        
    if slide.has_notes_slide and slide.notes_slide.notes_text_frame:
        nt = slide.notes_slide.notes_text_frame.text.strip()
        if nt:
            print(f"\nSPEAKER NOTES:\n{nt}")
