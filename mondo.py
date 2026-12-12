import sys
import os
import numpy as np
import pandas as pd
from mondo_obo_parser import OBOReader

pth = "mondo.obo"
data = [term for term in OBOReader(pth, load_typedefs=False) if term.item_id]
mondo = pd.DataFrame([{'id':x.item_id, 
                             'name':x.name, 
                             'definition':x.definition,
                             'is_obsolete':x.is_obsolete,                           
                             'replace': x.replaced_by} for x in data]) #(56601, 5)
mondo.dropna(subset=['id'],inplace=True)
mondo = mondo[mondo['id'].str.strip() != '']
print(set([len(i) for i in mondo['id']])) #{13}
print(mondo.shape,len(set(mondo['id']))) #30371 30371 {None}
mondo_terms = mondo[['id','name','is_obsolete','definition','replace']] 
mondo_terms.to_csv('mondo_def.tsv',sep='\t',index=False)
mondo_terms.dropna(subset=['replace'],inplace=True)
print(mondo_terms.shape)
mondo_terms[['id','name','is_obsolete','replace']].to_csv('mondo_replace.tsv',sep='\t',index=False)

mondo_xrefs = []
for x in data: # GOTerm('00001'):
    if x.xrefs: 
        for xref in x.xrefs:  #{'Orphanet:377788', 'SCTID:64572001',
            if xref is not None: 
                ont, separator, name = xref.partition(':')
                if not separator:
                    ont, name = '', xref
                mondo_xrefs.append({'ontology_id':xref,'ontology':ont,'id':name, 'mondo_id':x.item_id})    #[{'ontology_id': '377788', 'ontology': 'Orphanet', 'mondo_id': '0000001'}]         
mondo_xrefs = pd.DataFrame(mondo_xrefs).drop_duplicates() # (137093, 4)
mondo_xrefs.dropna(inplace=True) #(137093, 4)
print(mondo_xrefs.shape)
mondo_xrefs.to_csv('mondo_refer.tsv',sep='\t',index=False)
# print('references to the following ontologies are available:')  
print(np.unique(mondo_xrefs.get('ontology').values))
# # '''
# # ['CSP' 'DECIPHER' 'DOID' 'EFO' 'GARD' 'GTR' 'HGNC' 'HP' 'ICD10CM'
#  'ICD10WHO' 'ICD9' 'ICD9CM' 'ICDO' 'IDO' 'MEDGEN' 'MESH' 'MFOMD' 'MPATH'
#  'MTH' 'MedDRA' 'NANDO' 'NCIT' 'NDFRT' 'NORD' 'OBI' 'OGMS' 'OMIA' 'OMIM'
#  'OMIMPS' 'ONCOTREE' 'Orphanet' 'PMID' 'SCDO' 'SCTID' 'UMLS' 'Wikipedia'
#  'birnlex' 'icd11.foundation' 'nlxdys']
# # '''

mondo_alt = []
for x in data: #GOTerm('00001'):
    if x.alt_ids: #{'ordo_disorder'}
        for sub in x.alt_ids: #'ordo_disorder'
            mondo_alt.append({'mondo_id':x.item_id, 'alt_ids':sub})    #(73836, 2)  [{'id': '0000001', 'subset': 'ordo_disorder'}]        
mondo_alt = pd.DataFrame(mondo_alt).drop_duplicates() 
mondo_alt.dropna(inplace=True) #(73836, 2)
mondo_alt.drop_duplicates(inplace=True) #(73668, 2)
print(mondo_alt.shape)
mondo_alt.to_csv('mondo_alt.tsv',sep='\t', index=False)

mondo_consider = []
for x in data: #GOTerm('00001'):
    for target in x.consider:
        mondo_consider.append({'mondo_id': x.item_id, 'consider': target})
mondo_consider = pd.DataFrame(mondo_consider, columns=['mondo_id', 'consider']).drop_duplicates()
mondo_consider.dropna(inplace=True) #(73836, 2)
mondo_consider.drop_duplicates(inplace=True) #(73668, 2)
print(mondo_consider.shape)
mondo_consider.to_csv('mondo_consider.tsv',sep='\t', index=False)

mondo_subsets = []
for x in data: #GOTerm('00001'):
    if x.subsets: #{'ordo_disorder'}
        for sub in x.subsets: #'ordo_disorder'
            mondo_subsets.append({'mondo_id':x.item_id, 'subset':sub})    #(73836, 2)  [{'id': '0000001', 'subset': 'ordo_disorder'}]        
mondo_subsets = pd.DataFrame(mondo_subsets).drop_duplicates() 
mondo_subsets.dropna(inplace=True) #(73836, 2)
mondo_subsets.drop_duplicates(inplace=True) #(73668, 2)
print(mondo_subsets.shape)
mondo_subsets.to_csv('mondo_subsets.tsv',sep='\t', index=False)

mondo_parents = []
for x in data: #GOTerm('00001'):
    if x._parents: #{'ordo_disorder'}
        for sub in x._parents: #'ordo_disorder'
            mondo_parents.append({'mondo_id':x.item_id, 'parents':sub})    #(73836, 2)  [{'id': '0000001', 'subset': 'ordo_disorder'}]        
mondo_parents = pd.DataFrame(mondo_parents).drop_duplicates() 
mondo_parents.dropna(inplace=True) #(73836, 2)
mondo_parents.drop_duplicates(inplace=True) #(73668, 2)
print(mondo_parents.shape)
mondo_parents.to_csv('mondo_parents.tsv',sep='\t', index=False)

mondo_synonym = pd.DataFrame(
    [(term.item_id, source) for term in data for source in term.exact_synonym_sources],
    columns=['mondo_id', 'synonym'],
)
mondo_synonym.to_csv('mondo_synonym.tsv', sep='\t', index=False)

