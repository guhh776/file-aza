#!/usr/bin/env python3
"""
Script to modify the Word document XML content
"""

import os
import re
import shutil

def modify_student_name(xml_content):
    """Change student name from Kamoliddinov to Avazbekov"""
    # Change the full name in the table
    xml_content = xml_content.replace(
        '<w:t>A.</w:t></w:r><w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:color w:val="000000" w:themeColor="text1"/><w:sz w:val="28"/><w:szCs w:val="28"/></w:rPr><w:t xml:space="preserve"> </w:t></w:r><w:r w:rsidR="005960DC" w:rsidRPr="006172DB"><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:color w:val="000000" w:themeColor="text1"/><w:sz w:val="28"/><w:szCs w:val="28"/></w:rPr><w:t>K</w:t></w:r><w:r w:rsidRPr="006172DB"><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:color w:val="000000" w:themeColor="text1"/><w:sz w:val="28"/><w:szCs w:val="28"/></w:rPr><w:t>amoliddinov</w:t>',
        '<w:t>Avazbekov. A</w:t>'
    )
    
    # Change author name in metadata
    xml_content = xml_content.replace('Kamoliddinov Abduvohid', 'Avazbekov Akmal')
    
    return xml_content


def modify_introduction_text(xml_content):
    """Modify the introduction (KIRISH) section"""
    # Replace VoxPsyche mentions with M5Chicken references
    xml_content = xml_content.replace('VoxPsyche AI', 'M5 Chicken')
    xml_content = xml_content.replace('VoxPsyche', 'M5 Chicken')
    
    # Change some phrases to make it different
    xml_content = xml_content.replace(
        'Zamonaviy axborotlashgan jamiyatda',
        'Hozirgi kunda raqamlashgan jamiyatda'
    )
    
    xml_content = xml_content.replace(
        'An\'anaviy psixologik baholash usullari',
        'Oddiy taom yetkazib berish usullari'
    )
    
    xml_content = xml_content.replace(
        'sun\'iy intellekt texnologiyalarining jadal rivojlanishi',
        'zamonaviy texnologiyalarning tez rivojlanishi'
    )
    
    xml_content = xml_content.replace(
        'ovoz signallarini qayta ishlash va tahlil qilish',
        'onlayn buyurtmalarni qayta ishlash va tezkor yetkazib berish'
    )
    
    return xml_content


def modify_tables(xml_content):
    """Modify table contents"""
    
    # Modify table values - change some comparison data
    xml_content = xml_content.replace(
        '<w:t>Telefon yoki oflayn</w:t>',
        '<w:t>Telefon orqali</w:t>'
    )
    
    xml_content = xml_content.replace(
        '<w:t>Juda qulay</w:t>',
        '<w:t>Oson va tezkor</w:t>'
    )
    
    xml_content = xml_content.replace(
        '<w:t>Ilova orqali tez buyurtma berish</w:t>',
        '<w:t>Mobil dastur orqali buyurtma berish</w:t>'
    )
    
    xml_content = xml_content.replace(
        '<w:t>Karta yoki naqd orqali to\'lash</w:t>',
        '<w:t>Plastik karta yoki naqd to\'lov</w:t>'
    )
    
    # Change some technical terms
    xml_content = xml_content.replace(
        '<w:t>Cloud-based</w:t>',
        '<w:t>Bulutli server</w:t>'
    )
    
    xml_content = xml_content.replace(
        '<w:t>mikroxizmatlar integratsiyasi</w:t>',
        '<w:t>mikroservislar integratsiyasi</w:t>'
    )
    
    xml_content = xml_content.replace(
        '<w:t>One-click</w:t>',
        '<w:t>Bir bosishda</w:t>'
    )
    
    xml_content = xml_content.replace(
        '<w:t>2 daqiqadan 30 soniyagacha</w:t>',
        '<w:t>3 daqiqadan 45 soniyagacha</w:t>'
    )
    
    xml_content = xml_content.replace(
        '<w:t>4K</w:t>',
        '<w:t>Ultra HD</w:t>'
    )
    
    # Change number values in tables
    xml_content = xml_content.replace(
        '<w:t>20–30 ta</w:t>',
        '<w:t>15–25 ta</w:t>'
    )
    
    xml_content = xml_content.replace(
        '<w:t>100–150 ta</w:t>',
        '<w:t>80–120 ta</w:t>'
    )
    
    xml_content = xml_content.replace(
        '<w:t>300+ ta</w:t>',
        '<w:t>250+ ta</w:t>'
    )
    
    xml_content = xml_content.replace(
        '<w:t>500 nafar</w:t>',
        '<w:t>400 nafar</w:t>'
    )
    
    xml_content = xml_content.replace(
        '<w:t>3000 nafar</w:t>',
        '<w:t>2500 nafar</w:t>'
    )
    
    xml_content = xml_content.replace(
        '<w:t>10,000+ nafar</w:t>',
        '<w:t>8,000+ nafar</w:t>'
    )
    
    return xml_content


def main():
    doc_xml_path = '/projects/sandbox/file-aza/extracted/word/document.xml'
    
    print("Reading document.xml...")
    with open(doc_xml_path, 'r', encoding='utf-8') as f:
        xml_content = f.read()
    
    print("Modifying student name...")
    xml_content = modify_student_name(xml_content)
    
    print("Modifying introduction text...")
    xml_content = modify_introduction_text(xml_content)
    
    print("Modifying table contents...")
    xml_content = modify_tables(xml_content)
    
    print("Writing modified document.xml...")
    with open(doc_xml_path, 'w', encoding='utf-8') as f:
        f.write(xml_content)
    
    print("✓ Document modified successfully!")
    print("\nChanges made:")
    print("  - Student name: A. Kamoliddinov → Avazbekov. A")
    print("  - Introduction text modified")
    print("  - Table values updated")
    print("  - Statistical numbers changed")

if __name__ == "__main__":
    main()
