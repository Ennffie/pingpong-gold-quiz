# -*- coding: utf-8 -*-
import json, textwrap, pathlib

base = [
('歷史及發展','乒乓球最早大約起源於哪個地方？',['中國','英國','日本','瑞典'],1,'乒乓球起源於英國十九世紀末，由室內餐桌遊戲演變。'),
('歷史及發展','乒乓球在奧運會正式成為比賽項目是哪一年？',['1926年','1959年','1988年','2000年'],2,'1988年漢城奧運，乒乓球正式列入奧運比賽項目。'),
('歷史及發展','世界乒乓球錦標賽首次舉行是哪一年？',['1900年','1926年','1959年','1988年'],1,'世界乒乓球錦標賽於1926年首次舉行。'),
('歷史及發展','由2001年9月1日起，乒乓球賽制由每局21分改為每局多少分？',['9分','10分','11分','15分'],2,'由2001年9月1日起，每局由21分改為11分。'),
('歷史及發展','現代乒乓球「40+」通常代表甚麼？',['球拍厚度','新塑料球標誌','球網高度','比賽局數'],1,'國際乒聯現以40+作為新塑料球的標誌。'),
('歷史及發展','38毫米小球時代由甚麼時候起被40毫米大球取代？',['1988年','2000年10月1日','2001年9月1日','2014年'],1,'2000年10月1日起，40毫米大球取代38毫米小球。'),
('歷史及發展','從2008年起，國際乒聯逐步禁止使用甚麼？',['有毒及易揮發膠水','白色球','橫拍','塑料球'],0,'2008年開始，青少年及其後所有賽事禁止使用有毒及易揮發膠水。'),
('歷史及發展','新塑料乒乓球首次登上世界大賽舞台是2014年哪項賽事？',['女子世界杯','男單奧運','香港排名賽','全運會'],0,'手冊提到2014年女子世界杯首次使用新塑料球。'),
('歷史及發展','乒乓球英文名稱是？',['Table Tennis','Ping Running','Small Tennis','Desk Ball'],0,'乒乓球英文是 Table Tennis。'),
('歷史及發展','「ping-pong」熱潮約於哪一年蔓延全球？',['1800年','1900年','1959年','2014年'],1,'手冊提到1900年 ping-pong 熱潮蔓延全球。'),
('歷史及發展','第二次世界大戰令世界乒乓球錦標賽中斷多久？',['2年','4年','8年','12年'],2,'世界錦標賽因第二次世界大戰中斷八年。'),
('歷史及發展','1959年後世界乒乓球錦標賽改為多久舉行一次？',['每年','每兩年','每四年','不定期'],1,'1959年復賽後改為每兩年一屆。'),

('握拍與器材','握拍時最理想的力度是？',['越緊越好','越鬆越好','不能過緊或過鬆','只用手指尖拿住'],2,'過緊會令手腕僵硬，過鬆會影響力量和準確性。'),
('握拍與器材','橫拍握法主要用哪兩隻手指控制球拍及發力？',['尾指和無名指','食指和拇指','中指和尾指','拇指和尾指'],1,'橫拍握法用食指和拇指夾住及控制球拍。'),
('握拍與器材','直拍的拍柄相比橫拍通常較？',['長','短','闊一倍','沒有分別'],1,'直拍拍柄較橫拍短。'),
('握拍與器材','反貼膠的主要特徵是？',['表面平整、黏性強','顆粒最高','完全沒有摩擦','只能防守'],0,'反貼膠表面平整、黏性強，容易控制和製造旋轉。'),
('握拍與器材','防弧膠主要用來對付甚麼球？',['不轉球','強烈上旋弧圈球','發球失誤','高吊球'],1,'防弧膠旋轉弱、不太吃旋，常用於消除強烈上旋弧圈球。'),
('握拍與器材','長膠回球的旋轉特點是？',['永遠上旋','永遠下旋','通常形成來球的反旋轉','完全不可控'],2,'長膠常產生反旋轉。'),
('握拍與器材','海綿連膠皮總厚度不得超過多少？',['2毫米','3毫米','4毫米','5毫米'],2,'海綿連膠皮總厚度不超過4毫米。'),
('握拍與器材','比賽使用的膠皮需有甚麼標誌？',['NBA','ITTF 國際乒聯','FIFA','HKID'],1,'膠面必須印有ITTF標誌，並在現行核准名單內。'),
('握拍與器材','正膠較適合哪類打法？',['快攻/扣殺','純削球','完全不進攻','只發球'],0,'正膠速度快、突發性強，較常用於快攻或扣殺。'),
('握拍與器材','生膠相對正膠通常有甚麼特點？',['膠粒較硬，完全無變化','回球變化及飄忽性較大','只可用作球拍背面','不能比賽'],1,'生膠膠粒較軟，回球變化及飄忽性較大。'),
('握拍與器材','直拍打法較容易處理甚麼？',['枱內短球和製造旋轉','跳高','游泳','裁判工作'],0,'直拍較靈活，容易製造旋轉和控制枱內短球。'),
('握拍與器材','橫拍的優點之一是？',['照顧面較大，攻守皆宜','不能反手','只可發球','拍柄較短'],0,'橫拍照顧面較大，攻守皆宜。'),
('握拍與器材','現時大部分乒乓球運動員使用哪種握拍？',['橫拍','直拍','沒有球拍','雙手各一拍'],0,'手冊提到現時大部分運動員使用橫拍。'),
('握拍與器材','長膠一般顆粒高度約為？',['0.1毫米','1.5至1.7毫米','4厘米','15厘米'],1,'手冊提到長膠顆粒高度一般約1.5至1.7毫米。'),
('握拍與器材','下列哪一款膠皮較不易吃轉？',['長膠','普通反貼膠','球檯','球網'],0,'長膠低粘度，不易吃轉。'),
('握拍與器材','反貼膠最適合製造甚麼？',['旋轉','風聲','球網高度','分組名次'],0,'反貼膠黏性強，容易製造旋轉。'),
('握拍與器材','顆粒膠回球常會令對手覺得？',['變化大、下沉或不適應','一定彈高','完全無速度','必定犯規'],0,'顆粒膠可令回球變化、下沉或改變旋轉。'),
('握拍與器材','發球時握拍太緊會影響甚麼？',['手腕靈活性和爆發力','鞋帶','球檯尺寸','分數牌'],0,'握拍太緊會令手腕僵硬，影響發力及靈活性。'),
('握拍與器材','直拍背面三指應如何放置？',['自然彎曲按在球拍上','完全伸直離開球拍','握住球網','放入口袋'],0,'直拍背面三指並排自然彎曲，指尖按在球拍上。'),

('基本技術','基本功包括哪些主要元素？',['準確性、速度、力量、旋轉、落點','只包括力量','只包括跑步','只包括發球'],0,'基本功包括擊球準確性、速度、力量、旋轉和落點。'),
('基本技術','準備姿勢中，兩膝應該？',['完全伸直','微曲','跪下','只彎一邊'],1,'準備姿勢要求兩膝微曲，上身稍前傾。'),
('基本技術','右手執拍者準備姿勢通常哪隻腳稍前？',['左腳','右腳','兩腳完全並排不可前後','沒有要求'],0,'右手執拍者通常左腳稍前。'),
('基本技術','發上旋球時，球拍應大致怎樣摩擦球？',['由下向上','由上向下','完全不摩擦','只拍球底'],0,'由下向上摩擦球，會令球向上旋轉。'),
('基本技術','發下旋球時，對方接球較容易出現甚麼情況？',['彈高或出界','落網','一定得分','變成長膠'],1,'下旋球會下沉，處理不好容易落網。'),
('基本技術','接發球通常要判斷來球的甚麼？',['落點、旋轉，並配合步法','球員身高','觀眾人數','球拍價錢'],0,'接發球要判斷落點、旋轉，選擇合適站位和技術。'),
('基本技術','接發球站位距離球檯約多少？',['5-10厘米','30-40厘米','1米以上','完全貼住球檯'],1,'接發球站位距離球檯約30-40厘米。'),
('基本技術','正手近檯攻球的特點是？',['站位遠、動作大','站位近、速度快、動作小','一定要削球','只可打下旋'],1,'近檯攻球特點是站位近、速度快、動作小。'),
('基本技術','中檯正手攻球身體離球檯約多少？',['10厘米','30厘米','70厘米','2米'],2,'中檯攻球約離球檯70厘米。'),
('基本技術','反手攻球技術包括哪一項？',['反手快撥','背向球檯擊球','用腳踢球','只可擋球不可攻'],0,'反手攻球包括反手快撥、快帶、拉球、中檯對拉等。'),
('基本技術','直板反手推擋對哪類打法特別重要？',['直拍左推右攻','只削球打法','羽毛球打法','守門員打法'],0,'推擋對直拍左推右攻打法有重要地位。'),
('基本技術','搓球主要屬於哪類技術？',['過渡及戰術控制技術','只用作慶祝','一定直接得分','完全無旋轉'],0,'搓球是重要過渡技術，也是戰術運用的一部分。'),
('基本技術','步法的重要性主要在於？',['幫助在合適時間及位置擊球','只為了跑得靚','避免裁判看到','增加球拍重量'],0,'掌握步法可令球員在合適擊球時間和位置擊球。'),
('基本技術','準備姿勢中上身應該？',['稍前傾','向後仰','完全躺下','背向球檯'],0,'準備姿勢要求上身稍前傾。'),
('基本技術','準備姿勢中眼睛應該？',['注視來球','望向觀眾席','閉眼','只看球鞋'],0,'準備姿勢須注視來球。'),
('基本技術','發球大致有兩大發展方向：速度落點為主，以及？',['旋轉為主配合落點','只求高拋','只求擦網','只用反手'],0,'發球趨勢包括速度/落點為主，及旋轉為主配合落點。'),
('基本技術','側上、側下旋發球動作應盡量？',['相似','完全停止','每次大叫','不用摩擦'],0,'要儘量以相似動作發不同旋轉的球。'),
('基本技術','判斷來球斜直線，可觀察對方甚麼？',['拍面方向和揮臂方向','鞋的顏色','觀眾反應','球衣號碼'],0,'可從拍面所朝方向和揮臂方向判斷線路。'),
('基本技術','上旋來球通常特點是？',['速度快，落檯後衝力大','一定停止','一定下沉','沒有速度'],0,'上旋球速度快，落檯後衝力大。'),
('基本技術','下旋來球通常特點是？',['速度較慢，落檯後下沉','一定加速向上彈','完全無法接','必定出界'],0,'下旋速度較慢，落檯後衝力不大且下沉。'),
('基本技術','近檯正手攻球通常在球的哪個時段擊球？',['上升後期或最高點前','球落地第二次後','過網前','完全不看球'],0,'近檯攻球在上升後期或最高點前擊球。'),
('基本技術','正手攻球主要擊球部位是？',['中上部','球網','球拍柄','球檯側面'],0,'正手近檯攻球擊球中上部。'),
('基本技術','反手攻球時手臂需按來球旋轉調整甚麼？',['板形角度','球衣尺碼','球檯高度','分組人數'],0,'按旋轉強弱調整板形角度。'),
('基本技術','直板反面擊球又稱為？',['直板橫打','雙打','削球','抽籤'],0,'直板反面擊球亦即直板橫打。'),
('基本技術','搓長擺短屬於甚麼技術？',['搓控球技術','球檯安裝','裁判手勢','體能測試'],0,'搓長擺短是搓控球技術之必備。'),
('基本技術','加強下肢肌肉力量有助改善甚麼？',['步法移動速度','球的重量','膠皮厚度','球網高度'],0,'下肢力量、靈活性和柔韌性有助提高步法移動速度。'),
('基本技術','基本功訓練可幫助提升？',['擊球質量及動作連貫性','只提升身高','改變球檯顏色','減少規則'],0,'重複基本功訓練可提升擊球質量及動作連貫性。'),
('基本技術','接發球可用以下哪項技巧？',['擺短','跳高','游水','舉重'],0,'接發球可用剔、撥、推、拉、搓、削、擺短等。'),

('步法','單步是以甚麼為軸？',['一隻腳','兩隻手','球網','球拍柄'],0,'單步以一隻腳為軸，另一隻腳移動。'),
('步法','單步常用於處理甚麼球？',['接短枱球','遠距離高吊','觀眾席球','發球機維修'],0,'單步常用於接短枱球。'),
('步法','跳步和併步基本相似，但跳步有甚麼特點？',['有騰空動作','不能移動','只向後','不用腳'],0,'跳步有騰空動作，活動範圍比併步大。'),
('步法','遇到速度很快或角度較大的來球，可運用甚麼步法後退回球？',['交叉步','原地不動','坐下','只轉手腕'],0,'手冊提到遇快或大角度來球可用交叉步後退回球。'),
('步法','交叉步通常先以哪隻腳作支撐？',['靠近來球方向的腳','遠離來球方向的腳','雙手','球拍'],0,'交叉步先以靠近來球方向的腳作支撐腳。'),
('步法','步法評分重視手法與步法配合是否？',['協調靈活','完全分離','越慢越好','不需要'],0,'步法評分重視手法與步法配合的協調和靈活性。'),

('雙打','雙打技術建立在哪個基礎上？',['單打技術水平','球拍顏色','隊衣款式','抽籤運氣'],0,'雙打技術建立在單打技術基礎上。'),
('雙打','雙打中每名運動員擊球後應該？',['站在原地不動','讓位給同伴','離開球場','要求重發'],1,'雙打需要輪流交替擊球，擊球後要讓位給同伴。'),
('雙打','培養好的雙打配對通常需要？',['長期一起訓練磨合','只在賽前合練一次','兩人同姓','用同一款球鞋'],0,'雙打默契要靠長期訓練磨合。'),
('雙打','2004年奧運男雙銀牌的香港組合是？',['高禮澤 / 李靜','黃鎮廷 / 杜凱琹','何鈞傑 / 李皓晴','馬龍 / 樊振東'],0,'2004奧運男雙：高禮澤 / 李靜，銀牌。'),
('雙打','黃鎮廷 / 杜凱琹在多屆世界錦標賽取得哪個混雙成績？',['金牌','銀牌','銅牌','沒有參賽'],2,'黃鎮廷/杜凱琹多次於世錦賽混雙取得銅牌。'),
('雙打','雙打項目重要的原因之一是？',['團體賽可能有雙打場次，影響勝負','雙打不用規則','雙打一定比單打易','雙打沒有發球'],0,'雙打在團體賽和多項大賽中有重要位置。'),
('雙打','雙打比賽每方運動員需要如何擊球？',['輪流交替擊球','同一人連續擊球','兩人同時擊球','不用擊球'],0,'雙打需要每方運動員輪流交替擊球。'),
('雙打','雙打配合中，為同伴創造甚麼很關鍵？',['最佳擊球位置','最貴球拍','最長休息','最多觀眾'],0,'雙打擊球後讓位，為同伴創造最佳擊球位置很關鍵。'),
('雙打','臨時配搭有時能取得好成績，說明甚麼重要？',['個人技術水平','球衣顏色','抽籤筆','場館燈光'],0,'雙打仍建基於單打技術，個人技術水平很重要。'),
('雙打','乒總提升雙打項目獎金，希望運動員更重視甚麼？',['練習雙打技術','買新球鞋','改名','減少訓練'],0,'目的是希望運動員更認真投入雙打練習，提高本地雙打技術。'),

('打法類型','快攻型打法重點提高甚麼？',['攻球速度、力量及準確性','只提高身高','只練削球','只練發球擦網'],0,'快攻型要求重點提高攻球速度、力量及準確性。'),
('打法類型','快攻型打法的變化能力主要以甚麼為主？',['落點、快慢節奏變化','只靠球拍顏色','只靠大叫','完全不變'],0,'快攻型以落點和快慢節奏變化為主。'),
('打法類型','弧圈結合快攻型應提高甚麼？',['拉弧圈球的旋轉和力量','只提高削球弧線','只練長跑','避免進攻'],0,'弧圈/快攻結合型重視拉弧圈球的旋轉、力量、準確性和速度。'),
('打法類型','削球打法技術質量重點是？',['削球旋轉變化和穩健性','只求球越高越好','完全不需要步法','只做快攻'],0,'削球要求旋轉變化和穩健性，並控制削球弧線高度。'),
('打法類型','削球型球員心理要求較重視？',['心理穩定、耐力及毅力','只求刺激','容易放棄','只靠運氣'],0,'削球打法需要心理穩定，培養耐力及毅力。'),
('打法類型','以下哪位是快攻結合弧圈/弧圈結合快攻的代表人物例子？',['馬龍','裁判員','乒乓球檯','網柱'],0,'馬龍、樊振東、許昕等為相關打法代表例子。'),
('打法類型','快攻型體能要求重點包括？',['反應靈敏、擺速、步法及爆發力','只練坐姿','完全不用體能','只練拉筋'],0,'快攻型要提高反應、擺速、步法、爆發力和專項耐力。'),
('打法類型','弧圈結合快攻的變化能力主要以甚麼為主？',['旋轉變化','只靠喊聲','只靠球衣','完全不變'],0,'弧圈結合快攻以旋轉變化為主，配合落點和節奏。'),
('打法類型','削球打法除了防守，還要能及時做甚麼？',['防守與進攻轉換','離場','換球檯','停止比賽'],0,'削球打法要能及時進行防守與進攻的轉換變化。'),
('打法類型','快攻型心理要求包括？',['敢於拼搏、鬥志頑強、心理穩定','害怕進攻','容易放棄','完全不用心理'],0,'快攻型心理要求敢拼、鬥志頑強和穩定。'),

('賽制','國際公開錦標賽一般可包括以下哪個項目？',['男子單打','100米跑','跳高','游泳接力'],0,'乒乓球比賽項目包括單打、雙打、混雙及團體。'),
('賽制','比賽一般可採用哪種局制？',['三局兩勝、五局三勝或七局四勝','只打一局','十局六勝','沒有局數'],0,'常見三局兩勝、五局三勝、七局四勝。'),
('賽制','分組循環賽勝者得多少分？',['0分','1分','2分','5分'],2,'循環賽勝者得2分。'),
('賽制','分組循環賽敗者通常得多少分？',['0分','1分','2分','扣1分'],1,'敗者得1分。'),
('賽制','分組循環若兩人或以上積分相同，首先比較甚麼？',['相關成員之間勝負比率/場數','年齡','身高','球拍價錢'],0,'首先計算相關成員之間場數，再局數、分數。'),
('賽制','若用盡比較方式仍不能分出循環賽名次，應怎樣決定？',['抽籤','重考筆試','由觀眾投票','全部第一名'],0,'若仍無法解決積分相同，應以抽籤決定。'),
('賽制','五場單打團體賽中，每隊必須幾位隊員出賽？',['1位','2位','3位','5位'],2,'五場單打制每隊必須三位隊員出賽。'),
('賽制','五場單打團體賽中，一隊首先勝出幾場即結束全場？',['1場','2場','3場','5場'],2,'一隊首先獲勝三場，全場比賽結束。'),
('賽制','「四場單打及一場雙打」團體賽第三場是？',['雙打','暫停','教練比賽','體能測試'],0,'次序為A-X、B-Y、雙打、A-Y、B-X。'),
('賽制','單項比賽一般採用甚麼制度進行？',['淘汰制','只計身高','不計分','自由投票'],0,'單項比賽一般採用淘汰制。'),
('賽制','團體賽和單項預選賽可採用？',['淘汰制或分組循環制','只有抽籤制','體能測試制','不用比賽'],0,'團體賽和單項預選賽可按淘汰制或分組循環制進行。'),
('賽制','四單一雙團體賽每隊可有幾位隊員出賽？',['兩位、三位或四位','只限一位','一定五位','不限人數'],0,'四場單打及一場雙打制可有兩、三或四位隊員出賽。'),
('賽制','五場單打制第一場是？',['A 對 X','B 對 Y','雙打','A 對 Y'],0,'五場單打制次序：A-X、B-Y、C-Z、A-Y、B-X。'),
('賽制','五場單打制第三場是？',['C 對 Z','A 對 X','雙打','B 對 X'],0,'五場單打制第三場是C對Z。'),
('賽制','團體賽採用哪種賽制，應在哪裡註明？',['比賽章程','球拍底板','觀眾席','記分牌背面'],0,'選用之團體賽制必須在比賽章程中註明。'),

('比賽規則','標準乒乓球檯長度是多少？',['2.74米','1.525米','76厘米','15.25厘米'],0,'比賽檯面長2.74米。'),
('比賽規則','標準乒乓球檯闊度是多少？',['2.74米','1.525米','40毫米','2厘米'],1,'比賽檯面寬1.525米。'),
('比賽規則','標準乒乓球檯離地高度是多少？',['40厘米','76厘米','152.5厘米','274厘米'],1,'比賽檯面離地高76厘米。'),
('比賽規則','球檯邊線及端線寬度是多少？',['2厘米','3毫米','15.25厘米','40毫米'],0,'邊線及端線均為2厘米寬的白線。'),
('比賽規則','雙打中線寬度是多少？',['2厘米','3毫米','15.25厘米','40毫米'],1,'雙打中線為3毫米寬。'),
('比賽規則','球網頂端距離比賽檯面高度是多少？',['2厘米','3毫米','15.25厘米','76厘米'],2,'球網頂端距離比賽檯面15.25厘米。'),
('比賽規則','網柱外緣離開邊線外緣的距離是多少？',['15.25厘米','2.74米','1.525米','30厘米'],0,'網柱外緣離開邊線外緣15.25厘米。'),
('比賽規則','標準乒乓球直徑約為多少？',['20毫米','30毫米','40毫米','50毫米'],2,'球直徑約40毫米。'),
('比賽規則','標準乒乓球重量是多少？',['1.5克','2.7克','4克','15.25克'],1,'標準球重2.7克。'),
('比賽規則','比賽用球可以是甚麼顏色？',['白色或橙色及無光澤','紅色或藍色','任何螢光色','透明'],0,'球應呈白色或橙色及無光澤。'),
('比賽規則','標準球由30厘米高落到檯面，彈起高度約為？',['10厘米','15.25厘米','23厘米','76厘米'],2,'標準球由30厘米高落下彈起約23厘米。'),
('比賽規則','比賽檯面包括哪一部分？',['球檯上面的邊緣','上面邊緣以下側面','場外地板','觀眾席'],0,'比賽檯面包括球檯上面的邊緣，不包括側面。'),
('比賽規則','比賽檯面應是甚麼形狀？',['長方形','圓形','三角形','不規則形'],0,'比賽檯面應為長方形。'),
('比賽規則','比賽檯面應與水平面如何？',['平行','垂直','斜45度','沒有要求'],0,'檯面應與水平面平行。'),
('比賽規則','比賽檯面應呈甚麼顏色及質感？',['暗色、無光澤','螢光、反光','透明','金屬亮面'],0,'比賽檯面應呈暗色、無光澤。'),
('比賽規則','球網裝置包括球網、懸網繩、網柱及甚麼？',['固定在球檯上的夾鉗部分','球鞋','球衣','水樽'],0,'球網裝置包括球網、懸網繩、網柱及夾鉗部分。'),
('比賽規則','整個球網底邊應如何？',['盡量貼近比賽檯面','離檯面1米','完全不用貼近','放在地上'],0,'球網底邊應盡量貼近比賽檯面。'),
('比賽規則','球應用賽璐珞或類似的甚麼製成？',['塑料','木材','金屬','玻璃'],0,'球應用賽璐珞或類似塑料製成。'),
('比賽規則','雙打時中線應視為哪一半區的一部分？',['右半區','左半區','兩邊都不是','觀眾區'],0,'中線應視為右半區的一部分。'),
('比賽規則','比賽檯面由球網劃分為幾個相等檯區？',['兩個','三個','四個','沒有'],0,'球網把檯面劃分為兩個相等檯區。'),
('比賽規則','球網兩端繫在多高的網柱上？',['15.25厘米','76厘米','2.74米','40毫米'],0,'繩子兩端繫在高15.25厘米的直立網柱上。'),
('比賽規則','以下哪個數字是球檯高度？',['76厘米','2.7克','40毫米','3毫米'],0,'球檯離地高度是76厘米。'),
('比賽規則','以下哪個數字是球重量？',['2.7克','2.74米','1.525米','15.25厘米'],0,'乒乓球重2.7克。'),
('比賽規則','以下哪個數字是球直徑？',['40毫米','3毫米','2厘米','76厘米'],0,'球直徑約40毫米。'),

('考試資料','金章筆試總分是多少？',['15分','25分','30分','35分'],1,'官方分數表：金章/削球金章筆試總分25分。'),
('考試資料','金章筆試合格分是多少？',['11分','18分','20分','21分'],1,'官方分數表：金章筆試合格分18分。'),
('考試資料','金章跳章筆試總分是多少？',['25分','30分','35分','15分'],1,'金章/削球金章（跳章）筆試總分30分。'),
('考試資料','金章跳章筆試合格分是多少？',['18分','20分','21分','25分'],2,'金章跳章筆試合格分21分。'),
('考試資料','金章跳章考生筆試除金章範圍外，還要熟讀甚麼？',['銀章考試範圍','鑽章全部內容','游泳規則','足球規則'],0,'官方範圍列明跳章考生須同時熟讀銀章考試範圍。'),
('考試資料','金章或以上8至16歲考生，除技術及筆試外，還需要甚麼合格？',['體能測試','英文作文','游泳測試','音樂測試'],0,'2024年9月起金章或以上適齡考生增加體能測試要求。'),
('考試資料','除了銅章外，考生要獲章別及證書，通常需要哪兩項合格？',['技術試及筆試','唱歌及跳舞','跑步及游泳','畫畫及作文'],0,'除了銅章外，筆試及技術試均須合格。'),
('考試資料','金章筆試範圍以哪份文件為主要參考？',['章別獎勵計劃學習手冊','餐牌','港鐵路線圖','天氣報告'],0,'金章筆試範圍來自章別獎勵計劃學習手冊指定頁數。'),
('考試資料','金章筆試官方合格比例約為多少？',['72%','50%','90%','30%'],0,'18/25 = 72%，所以模擬考至少要答啱18題。'),
('考試資料','如果金章模擬考25題答啱17題，結果是？',['未合格','剛剛合格','滿分','跳章合格'],0,'金章筆試合格分是18分，17分仍未合格。'),
('考試資料','如果金章模擬考25題答啱18題，結果是？',['合格','未合格','0分','需要重考技術'],0,'18/25達到金章筆試合格分。'),
('考試資料','考前最有效的溫習方法之一是？',['重做錯題','只看封面','完全不做題','只換球拍'],0,'錯題代表弱項，重做最有效提升分數。'),
('考試資料','遊戲模式分數高低主要取決於？',['答中和速度','球拍價錢','身高','抽籤'],0,'本站遊戲模式越快答中越高分。'),
('考試資料','模擬考試模式為何不即時顯示答案？',['模擬真正考試壓力','因為沒有答案','為了減少題目','因為不能計分'],0,'考試模式要練習連續答題和時間壓力，所以不即時顯示答案。'),
('常見陷阱','2.74米是指乒乓球檯的甚麼？',['長度','闊度','高度','球網高度'],0,'2.74米是球檯長度。'),
('常見陷阱','1.525米是指乒乓球檯的甚麼？',['闊度','長度','高度','球重'],0,'1.525米是球檯闊度。'),
('常見陷阱','15.25厘米最常見是指甚麼？',['球網高度','球檯高度','球重','膠皮厚度'],0,'球網頂端距離檯面15.25厘米，網柱外緣亦離邊線15.25厘米。'),
('常見陷阱','2.7克是指甚麼？',['乒乓球重量','球檯高度','中線寬度','膠皮厚度'],0,'標準乒乓球重量是2.7克。'),
('常見陷阱','3毫米是指雙打的甚麼？',['中線寬度','邊線寬度','球直徑','球網高度'],0,'雙打中線寬3毫米。'),
('常見陷阱','2厘米是指球檯甚麼線的寬度？',['邊線及端線','雙打中線','網柱','球直徑'],0,'球檯邊線和端線均為2厘米。'),
('常見陷阱','40毫米是指？',['球直徑','膠皮厚度','球檯高度','邊線寬度'],0,'乒乓球直徑約40毫米。'),
('常見陷阱','4毫米是指？',['海綿連膠皮總厚度上限','球直徑','中線寬度','網柱距離'],0,'海綿連膠皮總厚度不超過4毫米。'),
('常見陷阱','76厘米是指？',['球檯離地高度','球網高度','球直徑','球重'],0,'球檯離地高76厘米。'),
('常見陷阱','循環賽勝者2分，敗者多少分？',['1分','0分','2分','3分'],0,'循環賽敗者得1分。'),
('常見陷阱','團體賽通常先勝幾場便結束全場？',['3場','1場','5場','7場'],0,'一隊首先勝出三場，全場比賽結束。'),
('常見陷阱','金章筆試合格線是？',['18/25','15/25','21/25','25/25'],0,'金章筆試18分合格，總分25分。'),
]

# ensure exactly 150 unique-ish questions; if over, keep first 150
qs = [{'t':t,'q':q,'o':o,'a':a,'e':e} for t,q,o,a,e in base[:150]]
assert len(qs) == 150, len(qs)

html = r'''<!doctype html>
<html lang="zh-Hant-HK"><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"/><title>香港乒乓球金章筆試練習</title>
<style>
:root{--bg:#f6f8fb;--card:#fff;--text:#102033;--muted:#667085;--blue:#2563eb;--green:#16a34a;--red:#dc2626;--orange:#ea580c;--line:#e5e7eb;--gold:#f59e0b;--pink:#ff7ac8;--kirby:#ffd7eb;--star:#ffe66d}*{box-sizing:border-box}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Noto Sans TC","Microsoft JhengHei",Arial,sans-serif;background:linear-gradient(180deg,#fff7e6 0,#f6f8fb 240px);color:var(--text)}body.kirby{background:radial-gradient(circle at 15% 5%,#fff 0 5%,transparent 6%),linear-gradient(180deg,#ffd7eb 0,#e4f0ff 52%,#fff8df 100%)}body.kirby .card{border-color:#ff9ed2;box-shadow:0 10px 28px rgba(255,122,200,.18)}body.kirby .btn.primary{background:#ff7ac8}body.kirby .badge{background:#fff6bf;color:#8a4a00;border-color:#ffd65a}body.kirby .bar{background:linear-gradient(90deg,#ff7ac8,#ffe66d,#7dd3fc)}.topbar{position:sticky;top:0;z-index:50;background:rgba(255,255,255,.88);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}.topbarInner{max-width:980px;margin:auto;padding:10px 16px;display:flex;align-items:center}.brand{display:inline-flex;align-items:center;gap:6px;font-weight:1000;font-size:16px;color:#1747a6;cursor:pointer;border-radius:10px;padding:6px 10px}.brand:hover{background:#eef4ff}body.kirby .brand{color:#d63384}body.kirby .brand:hover{background:#ffe4f3}header{padding:22px 16px 14px;max-width:980px;margin:auto}.badge{display:inline-flex;gap:6px;align-items:center;background:#fff3cd;color:#8a5a00;border:1px solid #ffe08a;border-radius:999px;padding:6px 10px;font-size:13px;font-weight:800}h1{font-size:26px;line-height:1.15;margin:12px 0 6px}.sub{color:var(--muted);font-size:14px;line-height:1.5}.wrap{max-width:980px;margin:auto;padding:0 16px 28px}.grid{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:12px 0}.stat{background:rgba(255,255,255,.86);border:1px solid var(--line);border-radius:14px;padding:12px}.stat b{display:block;font-size:22px}.stat span{font-size:12px;color:var(--muted)}.card{background:rgba(255,255,255,.95);border:1px solid var(--line);border-radius:18px;box-shadow:0 8px 28px rgba(15,23,42,.06);padding:16px;margin:12px 0}.modes,.players{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}.btn{border:0;border-radius:14px;padding:13px 14px;font-weight:900;font-size:15px;cursor:pointer;background:#eaf1ff;color:#1747a6}.btn.primary{background:var(--blue);color:white}.btn.gold{background:#f59e0b;color:#231400}.btn.ghost{background:#f3f4f6;color:#111827}.btn.danger{background:#fee2e2;color:#991b1b}.btn.kirby{background:#ff7ac8;color:white}.btn:disabled{opacity:.6}.row{display:flex;gap:8px;flex-wrap:wrap;align-items:center}.pill{font-size:12px;border-radius:999px;padding:5px 9px;background:#f1f5f9;color:#475569}.pill.bad{background:#fee2e2;color:#991b1b}.pill.good{background:#dcfce7;color:#166534}.progress{height:11px;border-radius:999px;background:#e5e7eb;overflow:hidden}.bar{height:100%;background:linear-gradient(90deg,#f59e0b,#22c55e);width:0%}.q{font-size:20px;font-weight:900;line-height:1.35;margin:12px 0}.opts{display:grid;gap:9px;margin-top:12px}.opt{width:100%;text-align:left;border:1.5px solid var(--line);background:white;border-radius:14px;padding:13px;font-size:16px;line-height:1.35}.opt.correct{border-color:#22c55e;background:#ecfdf5}.opt.wrong{border-color:#ef4444;background:#fef2f2}.explain{background:#f8fafc;border-left:5px solid #f59e0b;border-radius:10px;padding:12px;margin-top:12px;line-height:1.55}.hidden{display:none!important}.topic{font-size:13px;color:#2563eb;font-weight:800}.reviewItem{border:1px solid var(--line);border-radius:12px;padding:10px;margin:8px 0;background:#fff}.small{font-size:12px;color:var(--muted);line-height:1.45}.footer{font-size:12px;color:var(--muted);padding:18px 0;line-height:1.55}select{border:1px solid var(--line);border-radius:10px;padding:10px;background:#fff;font-size:14px;max-width:100%}.scorePop{font-size:34px;font-weight:1000;color:#16a34a;text-align:center;min-height:42px}.leader{display:grid;gap:8px}.leaderRow{display:flex;justify-content:space-between;border:1px solid var(--line);border-radius:12px;padding:10px;background:#fff}.nameBig{font-size:22px;font-weight:1000}.miniDash{display:grid;grid-template-columns:repeat(2,1fr);gap:10px}@media(max-width:640px){h1{font-size:23px}.grid,.miniDash{grid-template-columns:repeat(2,1fr)}.modes,.players{grid-template-columns:1fr}.card{border-radius:0;margin-left:-16px;margin-right:-16px;border-left:0;border-right:0}.q{font-size:18px}.opt{font-size:15px}.wrap{padding-bottom:70px}}
/* v7 readability + compact quiz top area */
body{font-size:18px;line-height:1.55}
.topbarInner{padding:5px 12px}.brand{font-size:17px;padding:5px 8px}
header{padding:8px 16px 4px}.badge{display:none}h1{font-size:24px;line-height:1.15;margin:4px 0}.ver{font-size:14px;color:var(--muted);font-weight:800;white-space:nowrap}.sub{display:none}
.wrap{padding-top:0}.card{padding:12px;margin:8px 0}.stat{padding:12px}.stat b{font-size:25px}.stat span{font-size:14px}
.btn{font-size:18px;padding:15px 16px;border-radius:16px}.pill{font-size:13px;padding:5px 9px}.progress{height:8px}
#quiz>.row:first-child{margin-bottom:4px}#quiz>.row:nth-of-type(2){display:none}.topic{font-size:14px;margin-top:4px}.scorePop{font-size:28px;min-height:26px;line-height:1}
.q{font-size:27px;line-height:1.42;margin:8px 0 10px}.opts{gap:8px;margin-top:8px}.opt{font-size:20px;line-height:1.45;padding:16px;border-radius:16px}
.small{font-size:14px;line-height:1.5}.footer{font-size:14px;line-height:1.6}select{font-size:16px;padding:12px}.nameBig{font-size:27px}.explain{font-size:16px;line-height:1.6;margin-top:8px;padding:10px}.leader,.weak,.opts{line-height:1.5}
@media(max-width:640px){body{font-size:17px}.topbarInner{padding:4px 10px}.brand{font-size:16px;padding:4px 7px}header{padding:6px 12px 2px}h1{font-size:20px}.card{padding:10px}.q{font-size:25px;margin-top:6px}.opt{font-size:19px;padding:15px}.btn{font-size:17px}.wrap{padding-bottom:45px}}
</style></head><body><div class="topbar"><div class="topbarInner"><span class="brand" onclick="goHome()">🏠 金章筆試練習</span></div></div><header><div class="badge" id="badge">🏓 金章筆試練習 · v2</div><h1 id="title">香港乒乓球金章筆試練習 <span class="ver">2026年8月版</span></h1><div class="sub">150題題庫 · 個人 Dashboard · 遊戲計分 · 官方金章模擬考（25分，18分合格）。題目為原創練習題，根據官方手冊範圍整理。</div></header><div class="wrap">
<section id="player" class="card"><h2>先揀考生</h2><div class="players"><button class="btn kirby" onclick="selectPlayer('Ansel')">⭐ Ansel<br><span class="small" style="color:white">Kirby Theme</span></button><button class="btn" onclick="selectPlayer('Tester A')">Tester A</button><button class="btn" onclick="selectPlayer('Tester B')">Tester B</button></div></section>
<section id="home" class="card hidden"><div class="row" style="justify-content:space-between"><div><div class="nameBig" id="who"></div><div class="small" id="themeNote"></div></div><button class="btn ghost" onclick="changePlayer()">轉人</button></div><div class="grid"><div class="stat"><b id="totalQ">150</b><span>題庫</span></div><div class="stat"><b id="gameBest">0</b><span>遊戲最高分</span></div><div class="stat"><b id="examBest">--</b><span>模擬考最佳</span></div><div class="stat"><b id="wrongCount">0</b><span>錯題簿</span></div></div><h2>模式</h2><div class="modes"><button class="btn primary" onclick="startQuiz('game')">🎮 遊戲模式<br><span class="small" style="color:white">越快答中越高分</span></button><button class="btn gold" onclick="startQuiz('exam')">📝 模擬考試<br><span class="small">25題｜18分合格</span></button><button class="btn" onclick="startQuiz('wrong')">🔁 錯題挑戰</button><button class="btn ghost" onclick="showTopics()">📚 分類專練</button><button class="btn ghost" onclick="showDashboard()">📊 個人Dashboard</button><button class="btn danger" onclick="resetMe()">清除本人成績</button></div><div id="topicBox" class="hidden" style="margin-top:12px"><div class="row"><select id="topicSelect"></select><button class="btn primary" onclick="startQuiz('topic')">開始分類練習</button></div></div><div class="explain"><b>建議：</b>平日玩「遊戲模式」刷熟常見題；考前用「模擬考試」練真實合格線。錯題簿會按個人分開儲存。</div></section>
<section id="dash" class="card hidden"><h2>📊 個人 Dashboard</h2><div class="miniDash"><div class="stat"><b id="dDone">0</b><span>總答題</span></div><div class="stat"><b id="dAcc">--</b><span>總答啱率</span></div><div class="stat"><b id="dGame">0</b><span>遊戲最高分</span></div><div class="stat"><b id="dExam">--</b><span>模擬考最佳</span></div></div><h3>🏆 排行榜</h3><div class="leader" id="leader"></div><h3>弱項分類</h3><div id="weak"></div><button class="btn ghost" onclick="goHome()">返回</button></section>
<section id="quiz" class="card hidden"><div class="row" style="justify-content:space-between"><span class="pill" id="modeLabel"></span><span class="pill" id="timer">00:00</span></div><div class="scorePop" id="scorePop"></div><div class="progress" style="margin:12px 0"><div class="bar" id="bar"></div></div><div class="row"><span class="pill" id="scoreNow">Score 0</span><span class="pill" id="streakNow">🔥 0 streak</span></div><div class="topic" id="topic"></div><div class="q" id="question"></div><div class="opts" id="opts"></div><div id="explain" class="explain hidden"></div><div class="row" style="margin-top:14px"><button id="nextBtn" class="btn primary hidden" onclick="nextQ()">下一題</button><button class="btn ghost" onclick="goHome()">返回</button></div></section>
<section id="result" class="card hidden"><h2 id="resultTitle">完成！</h2><div class="grid"><div class="stat"><b id="scoreText">0/0</b><span id="scoreLabel">分數</span></div><div class="stat"><b id="percentText">0%</b><span>正確率</span></div><div class="stat"><b id="timeText">--</b><span>用時</span></div><div class="stat"><b id="newWrongText">0</b><span>今次錯題</span></div></div><div id="advice" class="explain"></div><div class="row"><button class="btn primary" onclick="startQuiz('game')">再玩遊戲</button><button class="btn gold" onclick="startQuiz('exam')">再考一次</button><button class="btn" onclick="startQuiz('wrong')">重做錯題</button><button class="btn ghost" onclick="goHome()">返回首頁</button></div><h3>今次錯題</h3><div id="wrongList"></div></section><section class="footer">官方參考：恒生乒乓球學院「章別獎勵計劃學習手冊（2026年5月修訂）」及「章別筆試考試範圍」。本網站只作補習練習用途，並非官方考試題目或答案。</section></div>
<script>
const QUESTIONS = __QUESTIONS__;
const PLAYERS=['Ansel','Tester A','Tester B']; let player=localStorage.getItem('pp_player')||''; let state={}; let advanceTimer=null; function clearAdvance(){if(advanceTimer){clearTimeout(advanceTimer);advanceTimer=null}} const $=id=>document.getElementById(id); function key(){return 'pp_gold_v2_'+player} function defaultStats(){return {done:0,correct:0,wrongIds:[],gameBest:0,examBest:null,byTopic:{},history:[]}} function loadStats(p=player){return JSON.parse(localStorage.getItem('pp_gold_v2_'+p)||JSON.stringify(defaultStats()))} function saveStats(s){localStorage.setItem(key(),JSON.stringify(s));updateHomeStats()} function shuffle(a){const arr=[...a];for(let i=arr.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[arr[i],arr[j]]=[arr[j],arr[i]]}return arr} function prep(q){const order=shuffle(q.o.map((_,i)=>i));const o=order.map(i=>q.o[i]);return {...q,o,a:order.indexOf(q.a)}} function secs(){return Math.floor((Date.now()-state.start)/1000)} function selectPlayer(p){player=p;localStorage.setItem('pp_player',p); applyTheme(); $('player').classList.add('hidden');$('home').classList.remove('hidden'); updateHomeStats()} function changePlayer(){hideAll();$('player').classList.remove('hidden')} function applyTheme(){document.body.classList.toggle('kirby',player==='Ansel');$('badge').textContent=player==='Ansel'?'⭐ Kirby 金章筆試練習':'🏓 金章筆試練習 · v2'} function hideAll(){['player','home','dash','quiz','result'].forEach(x=>$(x).classList.add('hidden'))} function goHome(){clearAdvance();clearInterval(state.timer);hideAll(); if(!player){$('player').classList.remove('hidden');return} $('home').classList.remove('hidden');updateHomeStats()} function updateHomeStats(){if(!player)return; const s=loadStats(); $('who').textContent=player; $('themeNote').textContent=player==='Ansel'?'Kirby theme colours activated ⭐':'Default colours'; $('totalQ').textContent=QUESTIONS.length; $('gameBest').textContent=s.gameBest||0; $('examBest').textContent=s.examBest==null?'--':s.examBest+'/25'; $('wrongCount').textContent=s.wrongIds.length} function showTopics(){const topics=[...new Set(QUESTIONS.map(x=>x.t))];$('topicSelect').innerHTML=topics.map(t=>`<option>${t}</option>`).join('');$('topicBox').classList.toggle('hidden')} function startQuiz(mode){clearAdvance();let pool=QUESTIONS.map((q,i)=>prep({...q,id:i})); const stats=loadStats(); if(mode==='game')pool=shuffle(pool).slice(0,20); if(mode==='exam')pool=shuffle(pool).slice(0,25); if(mode==='wrong')pool=pool.filter(q=>stats.wrongIds.includes(q.id)); if(mode==='topic'){const t=$('topicSelect').value;pool=shuffle(pool.filter(q=>q.t===t)).slice(0,20)} if(!pool.length){alert('暫時冇錯題，先玩遊戲模式啦！');return startQuiz('game')} state={list:pool,i:0,correct:0,wrong:[],answered:false,start:Date.now(),timer:null,mode,score:0,streak:0,qStart:Date.now()}; hideAll();$('quiz').classList.remove('hidden'); $('modeLabel').textContent=mode==='game'?'🎮 遊戲模式：快答高分':mode==='exam'?'📝 模擬考試：25題/18分合格':mode==='wrong'?'🔁 錯題挑戰':'📚 分類專練'; clearInterval(state.timer); state.timer=setInterval(updateTimer,1000); updateTimer(); renderQ()} function updateTimer(){$('timer').textContent=String(Math.floor(secs()/60)).padStart(2,'0')+':'+String(secs()%60).padStart(2,'0')} function renderQ(){clearAdvance();const q=state.list[state.i]; state.answered=false; state.qStart=Date.now(); $('bar').style.width=(state.i/state.list.length*100)+'%'; $('topic').textContent=`${q.t} · 第 ${state.i+1}/${state.list.length} 題`; $('question').textContent=q.q; $('explain').classList.add('hidden'); $('nextBtn').classList.add('hidden'); $('scorePop').textContent=''; $('scoreNow').textContent='Score '+state.score; $('streakNow').textContent='🔥 '+state.streak+' streak'; $('opts').innerHTML=q.o.map((x,i)=>`<button class="opt" onclick="answer(${i})">${String.fromCharCode(65+i)}. ${x}</button>`).join('')} function answer(i){if(state.answered)return; state.answered=true; const q=state.list[state.i], ok=i===q.a, dt=(Date.now()-state.qStart)/1000; const btns=[...document.querySelectorAll('.opt')]; btns.forEach((b,idx)=>{if(state.mode!=='exam'&&idx===q.a)b.classList.add('correct'); if(state.mode!=='exam'&&idx===i&&idx!==q.a)b.classList.add('wrong'); b.disabled=true}); const stats=loadStats(); stats.done++; stats.byTopic[q.t]=stats.byTopic[q.t]||{done:0,correct:0}; stats.byTopic[q.t].done++; if(ok){state.correct++; stats.correct++; stats.byTopic[q.t].correct++; stats.wrongIds=stats.wrongIds.filter(x=>x!==q.id); let gain=state.mode==='game'||state.mode==='topic'||state.mode==='wrong'?Math.max(100,Math.round(1000-dt*70))+state.streak*50:1; state.score+=gain; state.streak++; $('scorePop').textContent='+'+gain+' ⭐'} else {state.wrong.push({...q,chosen:i}); if(!stats.wrongIds.includes(q.id))stats.wrongIds.push(q.id); state.streak=0; $('scorePop').textContent=''} saveStats(stats); $('scoreNow').textContent='Score '+state.score; $('streakNow').textContent='🔥 '+state.streak+' streak'; if(state.mode==='exam'){advanceTimer=setTimeout(nextQ,350)} else {$('explain').innerHTML=(ok?'✅ <b>答啱！</b>':'❌ <b>答錯。</b>')+'<br>'+q.e; $('explain').classList.remove('hidden'); advanceTimer=setTimeout(nextQ, ok?650:1200)} $('bar').style.width=((state.i+1)/state.list.length*100)+'%'} function nextQ(){state.i++; if(state.i>=state.list.length)return finish(); renderQ()} function finish(){clearAdvance();clearInterval(state.timer); hideAll(); $('result').classList.remove('hidden'); const total=state.list.length,pct=Math.round(state.correct/total*100),sec=secs(); const stats=loadStats(); if(state.mode==='game'||state.mode==='topic'||state.mode==='wrong'){if(state.score>(stats.gameBest||0))stats.gameBest=state.score; $('scoreText').textContent=state.score; $('scoreLabel').textContent='遊戲分數'; $('resultTitle').textContent='遊戲完成 ⭐ '+state.score+' 分'} else {if(stats.examBest==null||state.correct>stats.examBest)stats.examBest=state.correct; $('scoreText').textContent=state.correct+'/25'; $('scoreLabel').textContent='官方模擬分'; $('resultTitle').textContent=state.correct>=18?'✅ 模擬考合格！':'💪 未合格，再練錯題'} stats.history.push({date:new Date().toLocaleString('zh-HK'),mode:state.mode,score:state.mode==='exam'?state.correct:state.score,correct:state.correct,total}); stats.history=stats.history.slice(-20); localStorage.setItem(key(),JSON.stringify(stats)); $('percentText').textContent=pct+'%'; $('timeText').textContent=Math.floor(sec/60)+'分'+(sec%60)+'秒'; $('newWrongText').textContent=state.wrong.length; $('advice').innerHTML=state.mode==='exam'?(state.correct>=18?'已達金章筆試合格線（18/25）。考前繼續做錯題保持穩定。':'金章筆試18/25合格。建議重做錯題簿，再做分類專練。'):(pct>=80?'好叻！可以挑戰模擬考。':'先重做錯題，分數會升得最快。'); $('wrongList').innerHTML=state.wrong.length?state.wrong.map(w=>`<div class="reviewItem"><b>${w.q}</b><div class="small">你答：${w.o[w.chosen]}<br>正確：${w.o[w.a]}<br>${w.e}</div></div>`).join(''):'<div class="small">今次冇錯題，好嘢！</div>'; updateHomeStats()} function showDashboard(){const s=loadStats(); hideAll();$('dash').classList.remove('hidden');$('dDone').textContent=s.done;$('dAcc').textContent=s.done?Math.round(s.correct/s.done*100)+'%':'--';$('dGame').textContent=s.gameBest||0;$('dExam').textContent=s.examBest==null?'--':s.examBest+'/25'; const ranks=PLAYERS.map(p=>({p,s:loadStats(p)})).sort((a,b)=>(b.s.gameBest||0)-(a.s.gameBest||0)); $('leader').innerHTML=ranks.map((r,i)=>`<div class="leaderRow"><b>${i+1}. ${r.p}</b><span>${r.s.gameBest||0} ⭐｜Exam ${r.s.examBest==null?'--':r.s.examBest+'/25'}</span></div>`).join(''); const weak=Object.entries(s.byTopic).map(([t,v])=>({t,acc:v.done?Math.round(v.correct/v.done*100):0,done:v.done})).sort((a,b)=>a.acc-b.acc).slice(0,5); $('weak').innerHTML=weak.length?weak.map(w=>`<div class="leaderRow"><b>${w.t}</b><span>${w.acc}%（${w.done}題）</span></div>`).join(''):'<div class="small">未有足夠數據，先玩一兩局。</div>'} function resetMe(){if(confirm('清除 '+player+' 的成績？')){localStorage.removeItem(key());updateHomeStats();alert('已清除')}} if(player){applyTheme();$('player').classList.add('hidden');$('home').classList.remove('hidden');updateHomeStats()}
</script></body></html>'''
html = html.replace('__QUESTIONS__', json.dumps(qs, ensure_ascii=False))
pathlib.Path('/Users/z/.hermes/pingpong/gold-quiz/index.html').write_text(html, encoding='utf-8')
print('written', len(qs), 'questions')
