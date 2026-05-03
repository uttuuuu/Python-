"""
wap to fill letter template given below with name and date
Letter=
         Dear <|name|>,
         You are selected!
         <|Date|>
"""
from dataclasses import replace

Letter="""
         Dear <|name|>,
         You are selected!
         <|Date|>
"""
print(Letter.replace("<|name|>","utkarsh").replace("<|Date|>","8 oct"))