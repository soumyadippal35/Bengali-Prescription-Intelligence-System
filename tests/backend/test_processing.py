from backend.core import process_ocr_text
from backend.utils.text_normalizer import normalize_ocr_text
from utils.bengali_generator import generate_bengali_explanation, to_bengali_number
from utils.medicine_matcher import find_medicine_match, load_medicine_records
from utils.prescription_parser import extract_dosage, extract_duration, extract_strength

DATASET = 'data/medicine_dataset.csv'
def test_normalization_preserves_dosage(): assert normalize_ocr_text(' Tab. Paracetamol  500 mg\r\n 1-0-1 ') == 'Tab. Paracetamol 500 mg\n1-0-1'
def test_match_exact_fuzzy_and_unmatched():
    records=load_medicine_records(DATASET)
    assert find_medicine_match('Paracetamol 500 mg',records)['confidence']==100
    assert find_medicine_match('Cetirizin 10 mg',records)['medicine']=='Cetirizine'
    assert find_medicine_match('UnknownFancyDrug',records)['medicine'] is None
def test_fields_and_bengali():
    text='Tab. Paracetamol 500 mg\n1-0-1\n5 days'
    assert extract_strength(text)=='500 mg' and extract_dosage(text)['night']=='1' and extract_duration(text)=='5'
    assert to_bengali_number('10')=='১০'
    assert '১টি' in generate_bengali_explanation({'medicine':'Paracetamol','morning':'1','afternoon':'0','night':'1','duration':'5'})
def test_multiple_entries():
    text='Tab. Paracetamol 500 mg\n1-0-1\n5 days\n\nTab. Cetirizine 10 mg\n0-0-1\n3 days'
    result=process_ocr_text(text,DATASET)
    assert [x['medicine'] for x in result['medicines']]==['Paracetamol','Cetirizine']
def test_empty_ocr(): assert process_ocr_text('',DATASET)['medicines']==[]
