#!/usr/bin/env python3
"""
Script to condense document by removing redundant paragraphs and extra spacing
"""

import os
import re

def condense_document(xml_content):
    """Remove redundant empty paragraphs and reduce spacing"""
    
    # Remove excessive empty paragraphs (keep only single empty paragraphs between sections)
    # This pattern matches multiple consecutive empty paragraph blocks
    empty_para_pattern = r'(<w:p[^>]*><w:pPr>.*?</w:pPr></w:p>\s*){3,}'
    xml_content = re.sub(empty_para_pattern, lambda m: m.group(0)[:len(m.group(0))//3], xml_content)
    
    # Reduce line spacing in some paragraphs (from 360 to 300)
    xml_content = xml_content.replace(
        '<w:spacing w:line="360" w:lineRule="auto"/>',
        '<w:spacing w:line="300" w:lineRule="auto"/>'
    )
    
    # Reduce spacing after paragraphs
    xml_content = xml_content.replace(
        '<w:spacing w:after="0" w:line="240" w:lineRule="auto"/>',
        '<w:spacing w:after="0" w:line="200" w:lineRule="auto"/>'
    )
    
    # Remove some redundant intro text to reduce pages
    # This removes repetitive explanatory text
    patterns_to_shorten = [
        # Shorten long explanations
        (r'Shu sababli, sun\'iy intellekt asosidagi avtomatlashtirilgan tizimlarni ishlab chiqish dolzarb ilmiy va amaliy masala hisoblanadi\.',
         'Shu sababli avtomatlashtirilgan tizimlar zarur.'),
        
        # Condense repetitive phrases
        (r'Bu esa inson psixologik holatini tezkor va aniq aniqlashda muayyan muammolarni keltirib chiqaradi\.',
         'Bu muammolarni keltirib chiqaradi.'),
    ]
    
    for pattern, replacement in patterns_to_shorten:
        xml_content = re.sub(pattern, replacement, xml_content)
    
    return xml_content

def main():
    doc_xml_path = '/projects/sandbox/file-aza/modified_extracted/word/document.xml'
    
    # Check if modified_extracted exists, if not use extracted
    if not os.path.exists(doc_xml_path):
        doc_xml_path = '/projects/sandbox/file-aza/extracted/word/document.xml'
    
    print(f"Reading document from: {doc_xml_path}")
    with open(doc_xml_path, 'r', encoding='utf-8') as f:
        xml_content = f.read()
    
    original_size = len(xml_content)
    print(f"Original document size: {original_size:,} characters")
    
    print("Condensing document...")
    xml_content = condense_document(xml_content)
    
    new_size = len(xml_content)
    reduction = original_size - new_size
    percentage = (reduction / original_size) * 100
    
    print(f"New document size: {new_size:,} characters")
    print(f"Reduction: {reduction:,} characters ({percentage:.1f}%)")
    
    print("Writing condensed document...")
    with open(doc_xml_path, 'w', encoding='utf-8') as f:
        f.write(xml_content)
    
    print("✓ Document condensed successfully!")
    print("\nChanges made:")
    print("  - Reduced line spacing")
    print("  - Removed redundant empty paragraphs")
    print("  - Shortened some explanatory text")

if __name__ == "__main__":
    main()
