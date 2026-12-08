import sys
import pptx

sys.stdout.reconfigure(encoding='utf-8')

prs = pptx.Presentation("deliverables/Bigdata_BCTT.pptx")
print(f"Total slides in Bigdata_BCTT.pptx: {len(prs.slides)}\n")

for idx, slide in enumerate(prs.slides):
    title = slide.shapes.title.text.strip().replace('\n', ' ') if slide.shapes.title and slide.shapes.title.text else "No title"
    
    # Extract shape texts
    shape_texts = []
    has_images = 0
    has_tables = 0
    for shape in slide.shapes:
        if shape.shape_type == pptx.enum.shapes.MSO_SHAPE_TYPE.PICTURE:
            has_images += 1
        elif shape.has_table:
            has_tables += 1
        elif shape.has_text_frame:
            txt = shape.text.strip().replace('\n', ' ')
            if txt and txt != title:
                shape_texts.append(txt[:80])
                
    # Notes
    notes = ""
    if slide.has_notes_slide and slide.notes_slide.notes_text_frame:
        notes = slide.notes_slide.notes_text_frame.text.strip()
        
    print(f"--- SLIDE {idx+1:2d}: {title} ---")
    print(f"  Images: {has_images}, Tables: {has_tables}")
    if shape_texts:
        print(f"  Snippet: {' | '.join(shape_texts[:3])[:120]}")
    if notes:
        print(f"  Notes: {notes[:100]}...")
    else:
        print(f"  Notes: (None)")
