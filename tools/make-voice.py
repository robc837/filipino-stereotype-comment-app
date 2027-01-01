import json,re,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
PH={'anak':'ɑnˈɑk','chicharron':'tʃˌitʃaɹˈon','sisig':'sˈisiɡ','tanduay':'tˈandwai','santonino':'sˈanto nˈinjo','ube':'ˈubɛ','putangina':'pˈutɑŋ inˈɑ','tangina':'tɑŋinˈɑ','gago':'ɡˈɑɡo','susmaryosep':'sˌusmɑɹjˈosɛp','aynako':'ˈaɪ nɑkˈo','lumpia':'lumpjˈɑ','lechon':'lɛtʃˈon','balut':'bɑlˈut','pancit':'pɑnsˈit','tito':'tˈito','tita':'tˈitɑ','sarap':'sɑɹˈɑp','bahala':'bɑhˈɑlɑ nˈɑ','pare':'pˈɑɹɛ','halohalo':'hˈɑlo hˈɑlo','lambanog':'lˌɑmbɑnˈoɡ','videoke':'vˌɪdiˈoʊki','adobo':'ɑdˈobo','tsinelas':'tʃinˈɛlɑs','barangay':'bˌɑɹɑŋɡˈaɪ'}
L='''thin1|I'm fucking starving.
thin2|Where's my rice?
thin3|My mother would cry. Feed me.
thin4|I look like a barbecue stick.
thin5|One {lumpia}. Just one. Okay, forty.
norm1|Okay. Just a small plate.
norm2|{sarap}!
norm3|Is there more rice?
norm4|I'm on a diet. Starting Monday.
norm5|Have you eaten? Eat. Fucking eat.
norm6|I'm not fat. I'm just happy.
big1|My blood pressure is fine, {gago}.
big2|The doctor can kiss my ass.
big3|More pork. Now.
big4|{aynako}. My button's gone.
big5|I can't see my fucking feet.
big6|It's all muscle, {pare}.
big7|My left arm is tingling. Pass the pork.
big8|{susmaryosep}, I'm huge.
big9|Is this a heart attack, or gas?
drunk1|I love you, {pare}. I fucking love you.
drunk2|One more shot. Then karaoke.
drunk3|I'm not drunk. You're drunk.
drunk4|I could have been a singer, you know.
drunk5|Who moved the fucking floor?
rice1|Rice is life, baby.
rice2|That's not enough fucking rice.
halohalo1|Oh shit! Brain freeze!
halohalo2|It has beans. So it's healthy.
pancit1|Noodles. For long life. Ha!
pancit2|Long noodles, long life, short of breath.
balut1|Don't look at it. Just swallow.
balut2|Crunchy bit. Lovely.
beer1|Ahh. Breakfast.
beer2|Cold as my ex-wife.
lechon1|The skin! Give me the fucking skin!
lechon2|Oh my god. {lechon}. I'm crying.
lechon3|Worth the stroke.
lumpia1|My {lumpia}! You feathered bastard!
lumpia2|{putangina}! Come back here!
lumpia3|That chicken's going in the {adobo}.
zap1|No! Not the rice!
zap2|Hey! I paid for that belly!
zap3|What the fuck is a salad?
zap4|That was my good {lechon}, you bastard.
zap5|My doctor put you up to this.
zap6|Oh, {tangina}.
bones1|I still want rice.
bones2|At least my blood pressure's good.
bones3|Use me for soup, {pare}.
poke1|Hey!
poke2|Fuck off!
poke3|That tickles, {gago}.
poke4|Careful. That's full of pork.
poke5|Buy me dinner first.
poke6|Stop it. I just ate.
cross1|I will get the fucking slipper!
cross2|Touch me again and you'll meet my {tsinelas}.
cross3|{putangina}! That's enough!
fart1|That was the dog.
fart2|Oh, that one was wet.
fart3|Nobody light a cigarette.
fart4|Excuse me. That was lunch.
fart5|Better out than in, {pare}.
fuse1|Oh shit. Oh shit.
fuse2|{susmaryosep}! I'm gonna blow!
fuse3|Call my sister! She's a nurse!
fuse4|It was the last {lumpia}!
fly1|Wheee! {putangina}!
fly2|Tell my wife I love pork!
float1|Is this heaven? Is there a buffet?
float2|I can see my house! Who's in my house?
sink1|I can't fucking swim!
sink2|Help! Glub. Save the {lechon}!
swim1|No, no, no, I can't swim!
swim2|Help! I'm a shit swimmer!
swim3|Seven thousand islands, and I can't fucking swim!
dry1|Never again. Fuck the sea.
dry2|I was floating. On purpose.
dry3|My phone was in my pocket!
back1|I'm back. What's for lunch?
back2|I died. There was no rice.
back3|Good as new. Where's the pork?
sing1|Shut up, everybody. This is my song.
sing2|This one's for the ladies.
sing3|Check. Check. Fucking check.
high1|Ooh yeah, baby!
high2|Feel the power!
high3|Goosebumps! Look! Goosebumps!
flat1|The microphone is broken!
flat2|Shit. Wrong key.
flat3|That's how the original goes!
flat4|Sorry. {lumpia} in my throat.
lost1|This machine is fucking broken!
lost2|That machine is racist.
lost3|My neighbours loved it. I need pork.
won1|One hundred! Suck my balls, Air Supply!
won2|Perfect score! Drinks for everybody!
night1|The night is young. My liver is not.
night2|Who's got the microphone?
night3|Just one beer. Said nobody, ever.
night4|My wife thinks I'm at church.
norm7|It's not stealing. They live in Canada.
norm8|My cousin's house? No. My house.
norm9|{santonino}, forgive me. But look at that pork.
halohalo3|{ube}! Purple is a vegetable.
halohalo4|Put {ube} on it. Put {ube} on everything.
drunk6|I sold my brother's land. Don't tell my brother.
drunk7|The {santonino} is looking at me funny.
poke9|Who sent you? Is it about the land title?
fuse5|{santonino}, save me!
night5|Party at my house. Okay, my cousin's house.
back4|I'm alive! And I'm keeping the house.
zap7|Take the rice. But don't touch my {ube}.
drunk8|{tanduay}! My best friend!
drunk9|Who finished the fucking {tanduay}?
night6|One glass of {tanduay}. Okay, one bottle.
big0|This belly? Pork and {tanduay}.
chicharron|Pass me the {chicharron}!
sisig|Where is the {sisig}?
sizzle1|Listen to that sizzle. Beautiful.
sizzle2|Pig face. My favourite fucking face.
crackle1|Crunchy! Like my knees.
crackle2|Where's the fucking vinegar?
pare1|{pare}, pass the {tanduay}!
pare2|{pare}, pass the ice!
pare3|{pare}, pass the San Miguel!
pare4|{pare}, pass the fucking vinegar!
pare5|{pare}, pass the microphone!
anak1|{anak}, pass the rice!
anak2|{anak}, pass the remote. And my slippers.
anak3|{anak}, pass the {lumpia}!
anak4|{anak}, pass the electric fan!
anak5|{anak}, pass the {lechon}. The skin!
anak6|{anak}, pass my blood pressure tablets.
anak7|{anak}, pass the foil. I'm taking this home.'''
L=L.replace('That machine is racist.','Who the fuck programmed this?')
# Filipino English: tapped r, five pure vowels, d and t for th, s for z, every vowel given its full value
ACCENT=[('wˈɜːɹ','wˈoɹ'),('wˈɜː','wˈoɾ'),('ʌʔn','ʌton'),('ʔn','ten'),('ɾ','t'),('ɡˌənə','ɡˌana'),('ɚɹ','ɛɾ'),('ɚ','ɛɾ'),('ɜːɹ','ɛɾ'),('ɜː','ɛɾ'),('ɝ','ɛɾ'),('eɪ','ɛi'),('aɪ','ai'),('ɔɪ','oi'),('oʊ','o'),('aʊ','au'),
 ('əl','ol'),('ɐ','a'),('ə','a'),('ʌ','a'),('æ','a'),('ɑː','a'),('ɑ','a'),('ɔː','o'),('ɔ','o'),('ʊ','u'),('ᵻ','i'),('ɪ','i'),('ː',''),('ð','d'),('θ','t'),('z','s'),('ʒ','ʒ'),('ɹ','ɾ')]
def accent(p):
    for a,b in ACCENT:p=p.replace(a,b)
    return p
# mostly a Spanish-trained voice, for the even rhythm and crisp consonants, warmed with an American one
def voice(mix):return sum(k.get_voice_style(n)*w for n,w in mix.items())
VOICE={'em_alex':.65,'am_fenrir':.35};SPEED=1.08
def phonemes(t):
    ph=''
    for part in re.split(r'(\{\w+\})',t):
        if part.startswith('{'):ph=ph.rstrip()+' '+PH[part[1:-1]]
        elif part.strip():
            p=k.tokenizer.phonemize(part,'en-us') if re.search(r'\w',part) else part.strip()
            ph+=p if not re.search(r'\w',part) or part[0] in ',.!?' else ' '+p
    return accent(ph.strip())
def say(t,mix=VOICE,speed=SPEED):
    a,_=k.create(phonemes(t),voice=voice(mix),speed=speed,is_phonemes=True)
    w=np.where(np.abs(a)>.012)[0];a=a[max(0,w[0]-480):w[-1]+1200]
    rms=np.sqrt(np.mean(a**2));return np.clip(a*min(.13/rms,.95/np.abs(a).max()),-1,1).astype(np.float32)
SR=24000
def main():
    out=[np.zeros(6000,np.float32)];pos=.25;VO={}
    for ln in L.split('\n'):
        i,t=ln.split('|');a=say(t);VO[i]=[round(pos,2),round(len(a)/SR,2)];out+=[a,np.zeros(6000,np.float32)];pos+=len(a)/SR+.25
    sf.write('voice.wav',np.concatenate(out),SR);json.dump(VO,open('vo.json','w'),separators=(',',':'))
if __name__=='__main__':main()
