import re

data = """
Nome do Restaurante,Telefone
Disk A Pizza,(41) 3233-9983
Gourmet Pra Você Food Delivery,(41) 99600-9035
Rout's Pizza Pub- Pizzaria Delivery,(41) 3357-9019 / Zap: (41) 98461-3386
"Avenida Paulista - Pizza, Pasta e Vino",(41) 3322-1441
Pizzaria La Pizza CWB®,(41) 3206-4888
Pizza Lídios,(41) 3078-1002
Manhattan Pizzaria - Somente Delivery,(41) 3521-0191
La Piova Pizzarias,Bacacheri (Sem telefone informado)
Qüi Si Mangia Bene - Batel,(41) 99151-4545
Le cheff pizza,(41) 98423-3253
Mafia da pizza,(41) 99845-8452
Pappone Pizza,Não informado
Armazém Colônia Forneria & Pizzaria Napoletana,(41) 3024-3737
Bosco Pizzaria,(41) 3085-4949
SUPREMA DELIVERY - REBOUÇAS,(41) 99666-6148

LANCHONETE E HAMB
Nome do Restaurante,Telefone
Pimpão Burguer,(41) 99820-4109
Fome Zero Lanches,(62) 99648-8570
Lanchonete do Cambará,(41) 99679-0800
Aero Lanches,(41) 3354-4800
"Entre amigos lanches, porções e bebidas delivery",(41) 98405-9861
Lanche Vila Verde,(41) 3148-1392
soraya lanches,(41) 3223-7614
Hamburgueria Delivery,(41) 99631-8488
Lanchonete Dias,Não informado
Charles Burguer,(41) 3339-4771
Baratíssimo Hamburgueria,(41) 99139-6634
Hambúrgueria Dos Guri,(41) 98842-0954
Chewie Burger and Beer,(41) 99898-4285
Gracco Burger Curitiba,(41) 99508-2101
Do Piru Delivery Burguer,(41) 98522-9999
Kawa Burger,(41) 99253-7160
O Aviador Burger & Beer,(41) 3014-6705
Hot-Dog da Thay,(41) 98426-2673
Brasa 41 Burger,(41) 98799-6551
THE FAT SMASH,(41) 99975-7623
Paradoja Batel,(41) 98807-6099
Queen's Snooker Burger Bar,(41) 3022-4390
"Hungry Burger, Sanduíches & Assados",(41) 99232-3852
smash to go burgers & saladas,(41) 98497-7535
Filadélfia Smash burger,(41) 98879-7407

MARMITEX
Nome do Restaurante,Telefone
Restaurante Empório do Sabor,(41) 3039-8414
Restaurante Centro kilo Grill,Não informado
Comendadoras Grill,(41) 3026-3130
Restaurante Chaparral,(41) 3232-5543
Restaurante Champa,(41) 3339-8986
DELIVERY DE MARMITEX DA SETE,(41) 99735-0370
Vó Lídia restaurante - Juvevê,(41) 3253-5992
Divina Marmitaria,(41) 99503-3959
Buffet Marmitex,Não informado
LF Marmitex Tempero Bom,(41) 98417-1076
Marmitas E Marmitex,(41) 98790-7712
Marmitex Victor,(41) 99647-4515
Restaurante Nonna Giovanna,(41) 3022-4653
Lanches & Marmitéx,(43) 99872-5405
Restaurante e Marmitex Levi'Sabor,(41) 3140-2100
Mestre Cuca Delivery Marmitex / Assados,(41) 99623-5130
Gulozetto Comida Caseira,(41) 99600-7808
disk marmitex show / weigert comida caseira,(41) 99579-7954
BUFFET CASEIRO,(41) 3233-6819
Alô Marmitex,(41) 3077-1376
Q frango,(41) 99265-1735
M.M Marmitex,Não informado
Restaurante Da Antoninha Marmitex,(41) 99832-9586
D'lain Marmitex,(44) 99878-9723
Restaurante Esquina do Sabor Mercês,(41) 99282-7007
Marmitex (Colombo),(41) 99732-6560
Tempero da Nona Marmitaria,(41) 98443-8041
MARMITEX DA'SARA,Não informado
Restaurante e marmitaria Da Hora.,(41) 99162-5522
Dia a Dia Restaurante - Café Metropolitan,(41) 99907-5762
Dona Lu Marmitex,(41) 99773-3492
Restaurante Tempero e Sabor da Baiana,(41) 99132-4643
Santo Canto Prato Executivo e Marmitex,(41) 99938-0293
Marmita Famiglia,(41) 99685-6229
Mf Marmitex,(41) 3675-8263

HOTDOG
Nome do Restaurante,Telefone
Cachorro Quente Praça Osório,(41) 99933-8297
Zaka Dog,(41) 3621-3787
Cachorro Quente do Roberto,(41) 99943-7310
Silvio Hot-dog,(41) 99622-8177
Jhoses Special Dog,(41) 3244-4998
Dogão Círculo Militar,(41) 99690-7327
Hot Dog Luizão,(41) 99901-8291
Hot Dog Estação,(41) 99953-8778
Pingo Dog,(41) 3343-1310
BIG DOG LANCHES,(41) 99890-9439
Dog do ale,(41) 98797-2894
Hot Dog Benassi - Água Verde,Não informado
Dog do Japa,(41) 99698-8380
OREIA HOTDOG E LANCHES,(41) 98864-5482
Hot Dog Tropicaliente,Não informado
Burger X-Fraldinha (Misto),(41) 99582-4518
McCartney Dog,(41) 99263-1482
Dog do Amigão,(41) 99192-9834
Dog do tio Jorge,(41) 98416-3713
The Dog,(41) 99994-9997
Dog do Jura,(41) 99635-8006
Hot dog do Tio Ze,(41) 99678-8031
Carrocinha Hot Dog e Burguer,(41) 98507-9537
Rei do Hot Dog,(41) 99538-5495
"""

vcf_template = """BEGIN:VCARD
VERSION:3.0
N:;{name};;;
FN:{name}
TEL;TYPE=CELL:{phone}
END:VCARD
"""

vcf_content = ""
for line in data.splitlines():
    if not line or line.startswith("Nome do Restaurante") or line.startswith("LANCHONETE") or line.startswith("MARMITEX") or line.startswith("HOTDOG"):
        continue
    
    parts = line.split(",", 1)
    if len(parts) == 2:
        name = parts[0].strip(' "')
        phones_str = parts[1]
        
        # Extract mobile numbers, format: (XX) 9XXXX-XXXX
        mobile_match = re.search(r'\((\d{2})\)\s*(9\d{4}-?\d{4})', phones_str)
        if mobile_match:
            ddd = mobile_match.group(1)
            number = mobile_match.group(2).replace("-", "")
            phone = f"+55{ddd}{number}"
            vcf_content += vcf_template.format(name=name, phone=phone)

with open('c:\\Users\\albin\\Desktop\\remotion\\contacts.vcf', 'w', encoding='utf-8') as f:
    f.write(vcf_content)

print(f"Generated vcf file with contacts.")
