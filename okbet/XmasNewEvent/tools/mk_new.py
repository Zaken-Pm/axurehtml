"""由 DailyChallenge_Frontend_v2.html 产生 X-BOMB 新活动详情页前台原型（XbombNewEvent_Frontend.html）。
调整：1 移除今日奖励看板＋中奖名单跑马灯；2 加入 VIP 返水卡＋Base 返水列＋单行可滑游戏图示（含返水比例）；
3 加入各游戏类型返水表（Slot／Live／Sport／Mini，Today／Yesterday，预设 Today）；4 每日任务放最后、只留投注任务。"""
import sys
p_in, p_out = sys.argv[1], sys.argv[2]
s = open(p_in, encoding='utf-8').read()


def rep(a, b, cnt=1):
    global s
    assert s.count(a) == cnt, (s.count(a), a[:90])
    s = s.replace(a, b)


G = {k: open(f'/home/claude/xb/g_{k}.b64').read() for k in ['superwin', 'romax', 'supergems', 'crystal777', 'dropball', 'megaace']}

# ---------------- 标题 ----------------
rep('<title>每日挑战活动 · 前台原型</title>', '<title>X-BOMB 新活动 · 前台原型</title>')

# ---------------- HTML：移除看板与跑马灯，插入新区块 ----------------
rep('''      <!-- 今日奖励看板（依设计稿：只有 Cash Bonus Claimed Today；金额为前端文字） -->
      <section class="M_rewardBoard" aria-labelledby="boardTitle">
        <h2 class="cgw__sr" id="boardTitle">Xmas Reward Board · Cash Bonus Claimed Today</h2>
        <div class="rewardBoard-amount rewardBoard-amount--cash" id="boardCash" aria-label="Cash Bonus Claimed Today"></div>
      </section>''',
'''      <!-- ⓪ 最上方（两页签共用）：目前 VIP 等级＋Base 返水（新消费活动 Slot／Live／Sport／Mini 最高比例）。More VIP Rebate → 切换为 VIP 等级列，可查看其他等级的 Base 比例 -->
      <section class="XR_panel XR_top" aria-label="VIP Rebate" id="xrTop">
        <i class="xrt-holly" aria-hidden="true"></i>
        <div class="xrt-head" id="xrHeadMine">
          <span class="xrv-ava" id="xrAva" aria-hidden="true"><i class="xrv-crown" aria-hidden="true">♛</i></span>
          <div class="xrv-lv"><span class="xrv-lvTitle">Current VIP level</span><b class="xrv-lvBig" id="xrVip">VIP4</b></div>
          <button class="xrt-more" id="xrMore" aria-expanded="false" aria-controls="xrHeadMore">More VIP Rebate<b aria-hidden="true">›</b></button>
        </div>
        <div class="xrt-head xrt-head--more" id="xrHeadMore" hidden>
          <button class="xrt-back" id="xrBack" aria-label="Back to my VIP level">‹</button>
          <div class="xrt-chips" id="xrChips" role="tablist" aria-label="VIP levels"></div>
        </div>
        <div class="xrt-orn" aria-hidden="true"><i>❄</i></div>
        <div class="xrg-base" id="xrBase">
          <i class="xr-ico xr-ico--pad" aria-hidden="true"></i>
          <div class="xrg-baseInfo"><b id="xrBaseRate">Base 7.0 %</b><span>All Games</span></div>
          <i class="xrg-vline" aria-hidden="true"></i>
          <span class="xrg-baseAmt"><i class="xr-ico xr-ico--coin" aria-hidden="true"></i><b id="xrBaseAmt">0.00</b></span>
        </div>
        <p class="xrt-empty" id="xrBaseEmpty" hidden>No base rebate for this VIP level.</p>
        <!-- 指定游戏（Base 下方；不受日期页签影响）：单行可滑，徽章＝vip返水加码活动比例（复数活动同时开启时加总） -->
        <div class="xrg-row" id="xrGames" role="list" tabindex="0" aria-label="Games（左右滑动）"></div>
      </section>
      <!-- ① 返水奖励（日期页签与表格同一区块）：标题 → 资料夹式页签 Today／Yesterday（预设 Today）→ 页签内容（派发状态＋各游戏类型投注明细）
           切换页签只更新页签内容；Today＝今日投注、明日 1:00 AM 派发（倒数）；Yesterday＝昨日投注、今日 1:00 AM 已派发 -->
      <section class="XR_panel XR_reward" aria-labelledby="xrCashTitle" id="xrReward">
        <h3 class="xrr-title" id="xrCashTitle">Total Rebate</h3>
        <div class="xrr-tabs" role="tablist" aria-label="Date">
          <button class="xrp-tab is-on" role="tab" id="xrTabToday" aria-selected="true" aria-controls="xrPanes" data-tab="today">Today</button>
          <button class="xrp-tab" role="tab" id="xrTabYday" aria-selected="false" aria-controls="xrPanes" data-tab="yday">Yesterday</button>
        </div>
        <div class="xrr-body" role="tabpanel" id="xrPanes">
          <p class="xrv-arrive" data-xr-tab="today"><i class="xr-ico xr-ico--clock" aria-hidden="true"></i><span>Rewards Arrive In: <b id="xrArrive">--:--:--</b> At 1:00 AM</span></p>
          <p class="xrv-arrive xrv-arrive--done" data-xr-tab="yday" hidden><i class="xrv-check" aria-hidden="true">✓</i><span>Distributed at 1:00 AM Today</span></p>
          <div class="xrc-scroll" tabindex="0" aria-label="Rebate by Game Type"><table class="xrc-tbl" id="xrTbl"></table></div>
          <p class="xrc-note" id="xrNote" data-xr-tab="today">*Data is updated every 10 minutes.</p>
        </div>
      </section>''')

rep('''          <!-- 领取播报（依设计稿；示意其他会员的领取纪录，名称遮罩、每 3 秒轮播） -->
          <section class="M_claimTicker" aria-label="Recent claims"><div class="claimTicker-view" id="tickView" aria-live="off"></div></section>
''', '')


# ---------------- 原型控制面板 ----------------
rep('''      <button data-sim="bet-slot">模拟 Slot 投注 +10,000（×50%）</button>
      <button data-sim="bet-sport">模拟 Sport 投注 +10,000（×150%）</button>
      <button data-sim="dep">模拟充值 +5,000</button>''',
'''      <button data-sim="bet-slot">模拟 Slot 投注 +10,000（×50%）</button>
      <button data-sim="bet-live">模拟 Live 投注 +10,000（×250%）</button>
      <button data-sim="bet-sport">模拟 Sport 投注 +10,000（×150%）</button>
      <button data-sim="bet-mini">模拟 Mini 投注 +10,000（×100%）</button>
      <button data-sim="boostB">vip返水加码活动 B：开启中</button>''')
rep('''      <button data-sim="tick" id="simTick">领取播报：有资料</button>
''', '')
rep('投注量计算比例（后台示范值）：Slot 50%｜Live 250%｜Sport 150%｜Mini 100%；充值不套用比例。',
    '投注量计算比例（后台示范值）：Slot 50%｜Live 250%｜Sport 150%｜Mini 100%（只影响每日任务进度；游戏类型返水表以实际投注计算）。')

# ---------------- 活动规则：每日任务只有投注 ----------------
rep('<span>Complete your daily deposit or betting tiers</span>', '<span>Complete your daily betting tiers</span>')
rep('Make successful deposits or place qualifying bets based on each tier’s requirements.', 'Place qualifying bets based on each tier’s requirements.')
rep('Only qualifying deposits and bets completed during the promotion period count towards tier progress.', 'Only qualifying bets completed during the promotion period count towards tier progress.')

# ---------------- CSS ----------------
CSS = r'''
/* ===================== X-BOMB 新活动：返水区块（VIP 返水卡／游戏返水／游戏类型返水表） ===================== */
.XR_panel{position:relative;z-index:1;width:calc(350*var(--u));box-sizing:border-box;margin-top:calc(14*var(--u));
  border-radius:calc(16*var(--u));border:calc(2*var(--u)) solid #f2c35b;
  background:radial-gradient(120% 60% at 50% 0%,rgba(255,120,110,.22),transparent 60%),linear-gradient(180deg,#b5141f 0%,#8a0b15 55%,#6c0710 100%);
  box-shadow:0 0 0 calc(1*var(--u)) rgba(120,20,10,.8),0 calc(4*var(--u)) calc(14*var(--u)) rgba(0,0,0,.45),inset 0 0 calc(18*var(--u)) rgba(255,200,120,.18);
  color:#fff3d6;font-style:italic;}
/* 雪顶装饰 */
.XR_panel::before{content:"";position:absolute;left:calc(-4*var(--u));right:calc(-4*var(--u));top:calc(-9*var(--u));height:calc(16*var(--u));pointer-events:none;
  background:radial-gradient(calc(12*var(--u)) calc(9*var(--u)) at 8% 70%,#fff 98%,transparent),radial-gradient(calc(18*var(--u)) calc(10*var(--u)) at 26% 75%,#fff 98%,transparent),
    radial-gradient(calc(14*var(--u)) calc(8*var(--u)) at 47% 80%,#fff 98%,transparent),radial-gradient(calc(20*var(--u)) calc(10*var(--u)) at 70% 72%,#fff 98%,transparent),
    radial-gradient(calc(12*var(--u)) calc(8*var(--u)) at 92% 78%,#fff 98%,transparent),linear-gradient(#fff,#fff) 50% 100%/96% calc(6*var(--u)) no-repeat;
  filter:drop-shadow(0 calc(1.5*var(--u)) 0 #d6e6f2);}
/* 角落雪花 */
.XR_panel::after{content:"❄";position:absolute;right:calc(8*var(--u));bottom:calc(4*var(--u));font-size:calc(22*var(--u));line-height:1;color:rgba(255,255,255,.16);pointer-events:none;font-style:normal;}
.XR_vip{margin-top:calc(16*var(--u));}
.XR_reward{margin-top:calc(16*var(--u));padding:calc(16*var(--u)) calc(10*var(--u)) calc(12*var(--u));}
.xrr-title{margin:0 0 calc(12*var(--u));text-align:center;font-style:italic;font-weight:900;font-size:calc(18*var(--u));line-height:1.2;color:transparent;
  background:linear-gradient(180deg,#fff7c2 20%,#ffd24a 85%);-webkit-background-clip:text;background-clip:text;filter:drop-shadow(0 calc(1.5*var(--u)) 0 #6a0008);}
/* 资料夹式页签：选中页签与下方内容同底色、无下框线，连成一体 */
.xrr-tabs{position:relative;z-index:1;display:grid;grid-template-columns:1fr 1fr;gap:calc(6*var(--u));padding:0;}
.XR_reward .xrp-tab{position:relative;height:calc(40*var(--u));margin-bottom:calc(-1.5*var(--u));border:calc(1.5*var(--u)) solid rgba(255,214,120,.35);border-bottom:0;border-radius:calc(12*var(--u)) calc(12*var(--u)) 0 0;
  cursor:pointer;font-family:inherit;font-style:italic;font-weight:900;font-size:calc(17*var(--u));line-height:1;color:rgba(255,243,214,.55);background:linear-gradient(180deg,rgba(40,0,4,.35),rgba(40,0,4,.55));box-shadow:none;text-shadow:none;}
.XR_reward .xrp-tab.is-on{height:calc(44*var(--u));margin-top:calc(-4*var(--u));color:#ffd970;border-color:#f2c35b;background:linear-gradient(180deg,#5e0a12,#4a050c);text-shadow:0 calc(1*var(--u)) 0 #2a0004;}
.XR_reward .xrp-tab.is-on::before{content:"";position:absolute;transform:none;font-size:0;left:calc(14*var(--u));right:calc(14*var(--u));top:calc(-1.5*var(--u));height:calc(3*var(--u));border-radius:999px;background:linear-gradient(90deg,transparent,#ffd970,transparent);}
.XR_reward .xrp-tab.is-on::after{content:"";position:absolute;top:auto;transform:none;font-size:0;left:0;right:0;bottom:calc(-2*var(--u));height:calc(4*var(--u));background:#4a050c;}
.XR_reward .xrp-tab:not(.is-on):hover{color:rgba(255,243,214,.8);}
.xrr-body{position:relative;padding:calc(12*var(--u)) calc(8*var(--u)) calc(10*var(--u));border:calc(1.5*var(--u)) solid #f2c35b;border-radius:calc(12*var(--u));background:linear-gradient(180deg,#4a050c,#3a0308);}
.xrr-tabs + .xrr-body{border-top-left-radius:0;}
.xrr-tabs:has(.xrp-tab[data-tab="yday"].is-on) + .xrr-body{border-top-left-radius:calc(12*var(--u));border-top-right-radius:0;}
.XR_reward .xrv-arrive{margin:0;}
.XR_reward .xrc-scroll{margin-top:calc(12*var(--u));}
.XR_top .xrg-row{padding-top:calc(18*var(--u));padding-bottom:0;}
.XR_reward .xrc-note{margin:calc(8*var(--u)) 0 0;padding:0;background:none;text-align:left;font-size:calc(11*var(--u));font-weight:600;color:rgba(255,243,214,.7);}
/* ⓪ 最上方 VIP＋Base */
.XR_top{margin-top:calc(-58*var(--u));padding:calc(16*var(--u)) 0 calc(14*var(--u));}
.xrt-head{display:flex;align-items:center;gap:calc(9*var(--u));height:calc(62*var(--u));box-sizing:content-box;padding:0 calc(14*var(--u)) calc(12*var(--u));margin-bottom:calc(12*var(--u));border-bottom:calc(1*var(--u)) dashed rgba(255,214,120,.45);}
.xrt-head[hidden]{display:none;}
.xrt-head .xrv-lv{flex:1;}
.xrt-more{flex:none;display:inline-flex;align-items:center;gap:calc(4*var(--u));height:calc(30*var(--u));padding:0 calc(11*var(--u));border:0;border-radius:999px;cursor:pointer;
  font-family:inherit;font-style:italic;font-weight:800;font-size:calc(11.5*var(--u));line-height:1;color:#7a2a00;background:linear-gradient(180deg,#fff2b0,#ffd04f 50%,#f0a21c);box-shadow:0 calc(2*var(--u)) 0 #a85f06,0 0 calc(8*var(--u)) rgba(255,210,90,.55);}
.xrt-more b{font-size:calc(16*var(--u));line-height:1;}
.xrt-back{flex:none;width:calc(30*var(--u));height:calc(30*var(--u));border-radius:50%;border:0;cursor:pointer;font:900 calc(20*var(--u))/1 Arial,sans-serif;color:#7a2a00;padding-bottom:calc(2*var(--u));
  background:linear-gradient(180deg,#fff2b0,#ffcc45);box-shadow:0 calc(2*var(--u)) 0 #a85f06;}
.xrt-chips{flex:1;min-width:0;display:flex;gap:calc(6*var(--u));overflow-x:auto;scroll-snap-type:x proximity;padding:calc(10*var(--u)) calc(2*var(--u)) calc(4*var(--u));scrollbar-width:none;
  -webkit-mask-image:linear-gradient(90deg,#000 calc(100% - 20*var(--u)),transparent);mask-image:linear-gradient(90deg,#000 calc(100% - 20*var(--u)),transparent);}
.xrt-chips::-webkit-scrollbar{display:none;}
.xrt-chip{position:relative;flex:none;scroll-snap-align:center;height:calc(30*var(--u));padding:0 calc(11*var(--u));border-radius:999px;cursor:pointer;font-family:inherit;font-style:italic;font-weight:900;font-size:calc(13*var(--u));
  color:rgba(255,243,214,.8);background:linear-gradient(180deg,#5e0a12,#3d0207);border:calc(1.5*var(--u)) solid rgba(255,214,120,.5);}
.xrt-chip.is-on{color:#6a2a00;border-color:#fff6d0;background:linear-gradient(180deg,#fff2b0,#ffcc45 55%,#e89a16);box-shadow:0 0 calc(8*var(--u)) rgba(255,200,60,.6);}
.xrt-chip.is-me::after{content:"♛";position:absolute;left:50%;top:calc(-11*var(--u));transform:translateX(-50%);font-style:normal;font-size:calc(12*var(--u));line-height:1;color:#ffd24a;text-shadow:0 calc(1*var(--u)) 0 #9a5a00;}
.xrt-chip:focus-visible,.xrt-more:focus-visible,.xrt-back:focus-visible{outline:2px solid #fff;outline-offset:2px;}
.xrt-empty{margin:0 calc(12*var(--u));height:calc(61*var(--u));display:flex;align-items:center;justify-content:center;box-sizing:border-box;padding:0 calc(12*var(--u));border-radius:calc(12*var(--u));text-align:center;font-size:calc(13*var(--u));font-weight:700;color:rgba(255,243,214,.8);background:rgba(40,0,4,.45);box-shadow:inset 0 0 0 calc(1*var(--u)) rgba(255,214,120,.35);}
.xrt-empty[hidden],.xrg-base[hidden]{display:none!important;}
/* ① 返水金额卡：置中 */
.XR_vip .xrv-main{justify-content:center;}
.XR_vip .xrv-cash{flex:none;align-items:center;text-align:center;}
.XR_vip .xrv-t{font-size:calc(14*var(--u));}
.XR_vip .xrv-v .xr-ico{width:calc(26*var(--u));height:calc(26*var(--u));}
.XR_vip .xrv-v b{font-size:calc(30*var(--u));}
[data-xr-tab][hidden]{display:none!important;}
/* 页签 Today／Tomorrow（压在横幅底部） */
.XR_pageTabs{position:relative;z-index:2;display:grid;grid-template-columns:1fr 1fr;width:calc(350*var(--u));box-sizing:border-box;margin-top:calc(16*var(--u));padding:calc(4*var(--u));
  border-radius:999px;background:linear-gradient(180deg,#5e0a12,#3d0207);box-shadow:0 0 0 calc(2*var(--u)) #f2c35b,0 calc(4*var(--u)) calc(12*var(--u)) rgba(0,0,0,.5),inset 0 calc(2*var(--u)) calc(4*var(--u)) rgba(0,0,0,.45);}
.xrp-tab{position:relative;height:calc(42*var(--u));border:0;border-radius:999px;cursor:pointer;background:transparent;font-family:inherit;font-style:italic;font-weight:900;font-size:calc(18*var(--u));line-height:1;
  color:rgba(255,243,214,.65);letter-spacing:.02em;transition:color .2s;}
.xrp-tab.is-on{color:#7a2a00;background:linear-gradient(180deg,#fff2b0,#ffcf4c 55%,#f2a524);box-shadow:inset 0 calc(-3*var(--u)) 0 rgba(160,80,0,.35),0 0 calc(10*var(--u)) rgba(255,210,90,.55);text-shadow:0 calc(1*var(--u)) 0 rgba(255,255,255,.5);}
.xrp-tab.is-on::before,.xrp-tab.is-on::after{content:"❄";position:absolute;top:50%;transform:translateY(-50%);font-style:normal;font-size:calc(12*var(--u));color:rgba(160,80,0,.45);}
.xrp-tab.is-on::before{left:calc(16*var(--u));}.xrp-tab.is-on::after{right:calc(16*var(--u));}
.xrp-tab:focus-visible{outline:2px solid #fff;outline-offset:2px;}
.xr-title{margin:0 0 calc(10*var(--u));text-align:center;font-style:italic;font-weight:900;font-size:calc(16*var(--u));line-height:1.2;color:transparent;
  background:linear-gradient(180deg,#fff7c2 20%,#ffd24a 85%);-webkit-background-clip:text;background-clip:text;filter:drop-shadow(0 calc(1.5*var(--u)) 0 #6a0008);}
.xrv-check{display:inline-grid;place-items:center;width:calc(18*var(--u));height:calc(18*var(--u));border-radius:50%;font-style:normal;font-weight:900;font-size:calc(12*var(--u));color:#6a2a00;background:linear-gradient(180deg,#fff2b0,#ffcc45);}
.xr-ico{display:inline-block;flex:none;width:calc(18*var(--u));height:calc(18*var(--u));background:center/contain no-repeat;vertical-align:middle;}
.xr-ico--coin{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Ccircle cx='16' cy='16' r='14' fill='%23f5a623' stroke='%23b8700b' stroke-width='2'/%3E%3Ccircle cx='16' cy='16' r='10' fill='%23ffd54a'/%3E%3Ctext x='16' y='21' text-anchor='middle' font-size='13' font-weight='900' fill='%23b8700b' font-family='Arial'%3E%E2%82%B1%3C/text%3E%3C/svg%3E");}
.xr-ico--star{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Ccircle cx='16' cy='16' r='14' fill='%23e8344b' stroke='%23fff' stroke-width='2'/%3E%3Cpath d='M16 7l2.6 5.6 6.1.6-4.6 4.1 1.3 6-5.4-3.1-5.4 3.1 1.3-6-4.6-4.1 6.1-.6z' fill='%23fff'/%3E%3C/svg%3E");}
.xr-ico--clock{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Cpath d='M6 8l4-4M26 8l-4-4' stroke='%23ffd54a' stroke-width='3' stroke-linecap='round'/%3E%3Ccircle cx='16' cy='18' r='11' fill='%23e8344b' stroke='%23ffd54a' stroke-width='2.5'/%3E%3Ccircle cx='16' cy='18' r='7.5' fill='%23fff'/%3E%3Cpath d='M16 13v5l3 2' stroke='%23b8000f' stroke-width='2' fill='none' stroke-linecap='round'/%3E%3C/svg%3E");}
.xr-ico--pad{width:calc(36*var(--u));height:calc(36*var(--u));border-radius:50%;background:center/62% no-repeat,radial-gradient(circle at 35% 30%,#ffe9a8,#e7a72e 60%,#a86a0f);
  background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 40 28'%3E%3Cpath d='M10 3h20a9 9 0 019 10l-1 7a5 5 0 01-9 2l-3-4H14l-3 4a5 5 0 01-9-2l-1-7A9 9 0 0110 3z' fill='%238a0b15'/%3E%3Cpath d='M9 10v6M6 13h6' stroke='%23fff' stroke-width='2.4' stroke-linecap='round'/%3E%3Ccircle cx='29' cy='11' r='1.9' fill='%23ffd54a'/%3E%3Ccircle cx='33' cy='15' r='1.9' fill='%23ffd54a'/%3E%3C/svg%3E"),radial-gradient(circle at 35% 30%,#ffe9a8,#e7a72e 60%,#a86a0f);
  box-shadow:0 0 0 calc(2*var(--u)) #fff3d6;}
/* ① VIP 返水卡：左＝目前 VIP 等级（头像＋等级），右＝今日返水 Cash；下方奖励到帐倒数 */
.XR_vip{padding:calc(18*var(--u)) calc(14*var(--u)) calc(12*var(--u));}
.xrv-main{display:flex;align-items:center;gap:calc(14*var(--u));}
.xrv-me{flex:none;display:flex;align-items:center;gap:calc(9*var(--u));}
.xrv-ava{position:relative;width:calc(54*var(--u));height:calc(54*var(--u));border-radius:50%;flex:none;background:#fff center/cover no-repeat;
  border:calc(2.5*var(--u)) solid #ffd970;box-shadow:0 0 0 calc(2*var(--u)) rgba(120,20,10,.6),0 0 calc(12*var(--u)) rgba(255,200,80,.65);}
.xrv-crown{position:absolute;left:50%;top:calc(-15*var(--u));transform:translateX(-50%) rotate(-8deg);font-style:normal;font-size:calc(18*var(--u));line-height:1;color:#ffd24a;text-shadow:0 calc(1*var(--u)) 0 #9a5a00,0 0 calc(6*var(--u)) rgba(255,210,80,.8);}
.xrv-lv{display:flex;flex-direction:column;align-items:flex-start;gap:calc(4*var(--u));min-width:0;}
.xrv-lvTitle{font-weight:700;font-size:calc(11.5*var(--u));color:rgba(255,243,214,.85);white-space:nowrap;}
.xrv-lvBig{font-style:italic;font-weight:900;font-size:calc(20*var(--u));line-height:1;padding:calc(5*var(--u)) calc(14*var(--u)) calc(5*var(--u)) calc(11*var(--u));border-radius:calc(6*var(--u)) calc(14*var(--u));
  color:#6a2a00;background:linear-gradient(180deg,#fff2b0,#ffcc45 55%,#e89a16);box-shadow:inset 0 0 0 calc(1*var(--u)) #fff6d0,0 calc(2*var(--u)) 0 #a85f06,0 0 calc(10*var(--u)) rgba(255,200,60,.5);letter-spacing:.02em;}
.xrv-vline{align-self:stretch;width:calc(1.5*var(--u));margin:calc(2*var(--u)) 0;background:linear-gradient(180deg,transparent,rgba(255,214,120,.7),transparent);}
.xrv-cash{flex:1;min-width:0;display:flex;flex-direction:column;gap:calc(3*var(--u));}
.xrv-t{font-size:calc(12*var(--u));font-weight:700;color:rgba(255,243,214,.85);white-space:nowrap;}
.xrv-v{display:flex;align-items:center;gap:calc(5*var(--u));min-width:0;}
.xrv-v .xr-ico{width:calc(20*var(--u));height:calc(20*var(--u));}
.xrv-v b{font-size:calc(22*var(--u));font-weight:900;line-height:1.1;font-variant-numeric:tabular-nums;color:transparent;background:linear-gradient(180deg,#fdf48f 25%,#ffd950 82%);-webkit-background-clip:text;background-clip:text;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;}
.xrv-u{font-size:calc(11.5*var(--u));color:rgba(255,243,214,.7);font-weight:600;}
.xrv-arrive{margin:calc(14*var(--u)) 0 0;display:flex;align-items:center;justify-content:center;gap:calc(6*var(--u));padding:calc(7*var(--u)) calc(10*var(--u));border-radius:999px;
  font-size:calc(13*var(--u));font-weight:700;color:#fff3d6;background:linear-gradient(180deg,rgba(50,0,5,.65),rgba(30,0,3,.75));box-shadow:inset 0 0 0 calc(1*var(--u)) rgba(255,214,120,.45);}
.xrv-arrive b{color:#ffd970;font-variant-numeric:tabular-nums;}
/* ② 基础返水＋游戏返水 */
.XR_games{padding:calc(16*var(--u)) 0 calc(12*var(--u));}
.xrg-base{display:flex;align-items:center;gap:calc(10*var(--u));margin:0 calc(12*var(--u));padding:calc(9*var(--u)) calc(12*var(--u));border-radius:calc(12*var(--u));
  background:linear-gradient(180deg,#fff7e2,#ffe7b0);box-shadow:0 0 0 calc(1.5*var(--u)) #ffd970,inset 0 calc(-2*var(--u)) 0 rgba(200,120,20,.25);}
.xrg-baseInfo{display:flex;flex-direction:column;gap:calc(1*var(--u));min-width:0;}
.xrg-baseInfo b{font-size:calc(17*var(--u));font-weight:900;color:#d2410f;white-space:nowrap;}
.xrg-baseInfo span{font-size:calc(13*var(--u));font-weight:700;color:#6b3a1a;}
.xrg-vline{width:calc(1.5*var(--u));align-self:stretch;margin:calc(2*var(--u)) calc(4*var(--u));background:linear-gradient(180deg,transparent,#d99a3c,transparent);}
.xrg-baseAmt{flex:1;display:flex;align-items:center;justify-content:center;gap:calc(5*var(--u));}
.xrg-baseAmt .xr-ico{width:calc(22*var(--u));height:calc(22*var(--u));}
.xrg-baseAmt b{font-size:calc(20*var(--u));font-weight:900;color:#c8141a;font-variant-numeric:tabular-nums;}
.xrg-row{display:flex;gap:calc(10*var(--u));overflow-x:auto;overscroll-behavior-x:contain;scroll-snap-type:x mandatory;scroll-padding-inline:calc(12*var(--u));
  padding:calc(16*var(--u)) calc(12*var(--u)) calc(8*var(--u));scrollbar-width:none;
  -webkit-mask-image:linear-gradient(90deg,#000 calc(100% - 26*var(--u)),transparent);mask-image:linear-gradient(90deg,#000 calc(100% - 26*var(--u)),transparent);}
.xrg-row::-webkit-scrollbar{display:none;}
.xrg-row.is-end{-webkit-mask-image:none;mask-image:none;}
.xrg-item{flex:none;width:calc(92*var(--u));scroll-snap-align:start;position:relative;display:flex;flex-direction:column;gap:calc(6*var(--u));font-style:italic;}
.xrg-img{width:100%;aspect-ratio:1;border-radius:calc(10*var(--u));background:#fff center/cover no-repeat;box-shadow:0 0 0 calc(2*var(--u)) #f2c35b,0 calc(3*var(--u)) calc(8*var(--u)) rgba(0,0,0,.45);}
.xrg-flame{position:absolute;left:calc(-3*var(--u));top:calc(-4*var(--u));z-index:1;display:flex;align-items:baseline;min-width:calc(50*var(--u));box-sizing:border-box;padding:calc(4*var(--u)) calc(9*var(--u)) calc(4*var(--u)) calc(7*var(--u));
  border-radius:calc(12*var(--u)) calc(14*var(--u)) calc(14*var(--u)) calc(4*var(--u));background:linear-gradient(180deg,#ff8a3c,#f23a1e 55%,#c8141a);
  box-shadow:0 0 0 calc(1.5*var(--u)) #ffe08a,0 calc(2*var(--u)) calc(4*var(--u)) rgba(0,0,0,.4);color:#fff6c8;font-weight:900;text-shadow:0 calc(1*var(--u)) 0 #8a0b0b;}
.xrg-flame b{font-size:calc(16*var(--u));line-height:1;}
.xrg-flame i{font-size:calc(10*var(--u));font-style:normal;margin-left:calc(1*var(--u));}
.xrg-amt{display:flex;align-items:center;justify-content:center;gap:calc(4*var(--u));height:calc(24*var(--u));border-radius:999px;
  background:linear-gradient(180deg,#f35553,#c81c1a);box-shadow:0 0 0 calc(1.5*var(--u)) #ffe56a;font-size:calc(13*var(--u));font-weight:800;color:#fff;font-variant-numeric:tabular-nums;}
.xrg-amt .xr-ico{width:calc(15*var(--u));height:calc(15*var(--u));}
.xrg-hint{margin:calc(2*var(--u)) calc(12*var(--u)) 0;font-size:calc(11*var(--u));color:rgba(255,243,214,.7);font-weight:600;}
/* ③ 各游戏类型返水表 */
.XR_cat{padding:calc(16*var(--u)) calc(10*var(--u)) calc(10*var(--u));}
.xrc-scroll{border-radius:calc(10*var(--u))!important;}
.xrc-tabs{display:grid;grid-template-columns:1fr 1fr;gap:calc(6*var(--u));margin:0 calc(4*var(--u)) calc(-1*var(--u));}
.xrc-tab{height:calc(36*var(--u));border:0;cursor:pointer;border-radius:calc(12*var(--u)) calc(12*var(--u)) 0 0;font-family:inherit;font-style:italic;font-weight:900;font-size:calc(16*var(--u));line-height:1;
  color:rgba(255,243,214,.7);background:linear-gradient(180deg,#5e0a12,#470309);box-shadow:inset 0 0 0 calc(1*var(--u)) rgba(255,214,120,.35);}
.xrc-tab.is-on{color:#7a2a00;background:linear-gradient(180deg,#fff2b0,#ffcf4c 60%,#f2a524);box-shadow:inset 0 calc(-2*var(--u)) 0 rgba(160,80,0,.3);}
.xrc-scroll{overflow-x:auto;border-radius:0 0 calc(10*var(--u)) calc(10*var(--u));box-shadow:0 0 0 calc(1.5*var(--u)) #f2c35b;background:#fffaf0;scrollbar-width:thin;scrollbar-color:#e0a44a #fbe9cc;}
.xrc-tbl{border-collapse:separate;border-spacing:0;min-width:100%;font-style:normal;font-variant-numeric:tabular-nums;}
.xrc-tbl th,.xrc-tbl td{padding:calc(8*var(--u)) calc(8*var(--u));text-align:center;white-space:nowrap;font-size:calc(13*var(--u));border-right:calc(1*var(--u)) solid #f1d9b6;border-bottom:calc(1*var(--u)) solid #f1d9b6;}
.xrc-tbl thead th{background:linear-gradient(180deg,#e8344b,#b8101f);color:#fff;font-weight:800;font-style:italic;text-shadow:0 calc(1*var(--u)) 0 rgba(0,0,0,.35);}
.xrc-tbl thead th small{display:block;font-size:calc(11*var(--u));font-weight:700;color:#ffe08a;margin-top:calc(1*var(--u));}
.xrc-tbl tbody th{position:sticky;left:0;z-index:1;background:linear-gradient(180deg,#ffb36b,#f7893a);color:#fff;font-weight:800;font-style:italic;text-align:left;white-space:normal;width:calc(86*var(--u));min-width:calc(86*var(--u));line-height:1.25;text-shadow:0 calc(1*var(--u)) 0 rgba(140,40,0,.45);}
.xrc-tbl thead th:first-child{position:sticky;left:0;z-index:2;}
.xrc-tbl thead th:first-child,.xrc-tbl tbody th{box-sizing:border-box;width:calc(106*var(--u));min-width:calc(106*var(--u));max-width:calc(106*var(--u));}
.xrc-tbl .xrc-total{position:sticky;left:calc(106*var(--u));z-index:1;box-sizing:border-box;min-width:calc(84*var(--u));box-shadow:calc(3*var(--u)) 0 calc(4*var(--u)) rgba(120,40,0,.18);border-right:calc(1.5*var(--u)) solid #e9c08a;}
.xrc-tbl thead .xrc-total{z-index:2;}
.xrc-tbl td{color:#5a2a10;font-weight:700;background:#fffaf0;}
.xrc-tbl td small{display:block;font-size:calc(11*var(--u));color:#a0806a;font-weight:600;}
.xrc-tbl td.is-total{color:#c8141a;font-weight:900;background:#fff1d9;}
.xrc-tbl tr.xrc-bonus td{color:#c8141a;font-weight:900;}
.xrc-note{margin:calc(8*var(--u)) 0 0;padding:calc(6*var(--u)) calc(8*var(--u));border-radius:calc(8*var(--u));text-align:center;font-size:calc(12*var(--u));font-weight:700;color:#ffe08a;background:rgba(40,0,4,.45);}
/* ④ 每日任务置于最后 */
.M_content{margin-top:calc(22*var(--u));}
'''
EXTRA_TOP = r'''
/* ===================== 最上方 VIP＋Base＋游戏区块：精致化 ===================== */
.XR_top{isolation:isolate;
  background:
    radial-gradient(130% 55% at 50% 0%,rgba(255,150,120,.28),transparent 62%),
    url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='64' height='64' viewBox='0 0 64 64'%3E%3Cg fill='none' stroke='%23fff' stroke-opacity='.07' stroke-width='1.4' stroke-linecap='round'%3E%3Cpath d='M16 8v16M8 16h16M10.3 10.3l11.4 11.4M21.7 10.3L10.3 21.7'/%3E%3Cpath d='M48 38v12M42 44h12M43.8 39.8l8.4 8.4M52.2 39.8l-8.4 8.4'/%3E%3C/g%3E%3C/svg%3E") 0 0/calc(64*var(--u)) calc(64*var(--u)),
    linear-gradient(180deg,#c0182a 0%,#960d1a 48%,#6d0711 100%);
  box-shadow:0 0 0 calc(1*var(--u)) rgba(110,20,8,.85),0 calc(6*var(--u)) calc(18*var(--u)) rgba(0,0,0,.5),
    inset 0 0 0 calc(3*var(--u)) rgba(120,8,18,.9),inset 0 0 0 calc(4*var(--u)) rgba(255,214,120,.55),inset 0 calc(10*var(--u)) calc(24*var(--u)) rgba(255,190,140,.12);}
/* 左上角冬青 */
.xrt-holly{position:absolute;left:calc(-10*var(--u));top:calc(-14*var(--u));z-index:3;width:calc(54*var(--u));height:calc(40*var(--u));pointer-events:none;filter:drop-shadow(0 calc(2*var(--u)) calc(2*var(--u)) rgba(0,0,0,.35));
  background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 54 40'%3E%3Cpath d='M26 22C20 12 10 10 2 13c4 2 5 5 3 8 4-1 7 1 7 5 3-3 7-3 10-1 0-2 2-3 4-3z' fill='%231f7a3a' stroke='%23125a29' stroke-width='1'/%3E%3Cpath d='M28 22c5-10 15-13 23-11-3 2-4 5-2 8-4-1-7 1-7 5-3-3-7-2-10 0 0-2-2-2-4-2z' fill='%23278f45' stroke='%23125a29' stroke-width='1'/%3E%3Cpath d='M26 22C18 14 10 13 4 14M28 22c7-8 14-10 21-10' stroke='%23a8e0b2' stroke-opacity='.5' stroke-width='.8' fill='none'/%3E%3Ccircle cx='24' cy='25' r='4.2' fill='%23d8121f'/%3E%3Ccircle cx='31' cy='26' r='4.2' fill='%23e3192a'/%3E%3Ccircle cx='27.5' cy='31' r='4.2' fill='%23c80f1c'/%3E%3Ccircle cx='22.8' cy='23.6' r='1.2' fill='%23fff' fill-opacity='.8'/%3E%3Ccircle cx='29.8' cy='24.6' r='1.2' fill='%23fff' fill-opacity='.8'/%3E%3Ccircle cx='26.3' cy='29.6' r='1.2' fill='%23fff' fill-opacity='.8'/%3E%3C/svg%3E") center/contain no-repeat;}
/* 表头：去掉虚线，改用装饰分隔线 */
.XR_top .xrt-head{border-bottom:0;margin-bottom:0;padding-bottom:calc(8*var(--u));}
.xrt-orn{position:relative;height:calc(14*var(--u));margin:0 calc(16*var(--u)) calc(12*var(--u));display:flex;align-items:center;justify-content:center;}
.xrt-orn::before,.xrt-orn::after{content:"";flex:1;height:calc(1.5*var(--u));}
.xrt-orn::before{background:linear-gradient(90deg,transparent,rgba(255,214,120,.85));}
.xrt-orn::after{background:linear-gradient(90deg,rgba(255,214,120,.85),transparent);}
.xrt-orn i{font-style:normal;font-size:calc(13*var(--u));line-height:1;color:#ffd970;margin:0 calc(8*var(--u));text-shadow:0 0 calc(6*var(--u)) rgba(255,210,90,.8);}
/* 头像：金色环＋光晕 */
.XR_top .xrv-ava{border:0;box-shadow:0 0 0 calc(3*var(--u)) #6a0a12,0 0 calc(14*var(--u)) rgba(255,200,80,.55);}
.XR_top .xrv-ava::before{content:"";position:absolute;inset:calc(-3.5*var(--u));z-index:-1;border-radius:50%;
  background:conic-gradient(from 200deg,#fff6c6,#e9a321,#fff0a8,#b86f0c,#fff6c6,#e9a321,#fff6c6);}
.XR_top .xrt-head{isolation:isolate;}
.XR_top .xrv-crown{top:calc(-17*var(--u));font-size:calc(19*var(--u));}
/* 等级徽章：金属质感＋流光 */
.XR_top .xrv-lvTitle{font-size:calc(11*var(--u));letter-spacing:.04em;text-transform:uppercase;color:rgba(255,232,190,.85);}
.XR_top .xrv-lvBig{position:relative;overflow:hidden;font-size:calc(21*var(--u));padding:calc(5*var(--u)) calc(16*var(--u)) calc(5*var(--u)) calc(12*var(--u));
  background:linear-gradient(180deg,#fffbe0 0%,#ffe27a 38%,#f4b52a 62%,#d98a10 100%);color:#7a2c00;text-shadow:0 calc(1*var(--u)) 0 rgba(255,255,255,.6);
  box-shadow:inset 0 0 0 calc(1*var(--u)) rgba(255,255,255,.75),inset 0 calc(-2*var(--u)) 0 rgba(160,80,0,.35),0 calc(2*var(--u)) 0 #8a4a04,0 0 calc(12*var(--u)) rgba(255,200,60,.45);}
.XR_top .xrv-lvBig::after{content:"";position:absolute;top:0;bottom:0;width:40%;left:-60%;transform:skewX(-20deg);background:linear-gradient(90deg,transparent,rgba(255,255,255,.75),transparent);animation:xrShine 3.6s ease-in-out infinite;}
@keyframes xrShine{0%,60%{left:-60%}85%,100%{left:130%}}
/* More VIP Rebate 按钮 */
.XR_top .xrt-more{height:calc(32*var(--u));padding:0 calc(6*var(--u)) 0 calc(13*var(--u));gap:calc(6*var(--u));
  background:linear-gradient(180deg,#fffbe0,#ffe27a 40%,#f4b52a 70%,#e09612);box-shadow:inset 0 0 0 calc(1*var(--u)) rgba(255,255,255,.7),0 calc(2*var(--u)) 0 #8a4a04,0 calc(4*var(--u)) calc(10*var(--u)) rgba(0,0,0,.3);}
.XR_top .xrt-more b{display:inline-grid;place-items:center;width:calc(20*var(--u));height:calc(20*var(--u));border-radius:50%;font-size:calc(15*var(--u));color:#fff6d0;background:linear-gradient(180deg,#d8401a,#9a1208);box-shadow:inset 0 calc(1*var(--u)) 0 rgba(255,255,255,.35);}
/* Base 列：金框＋内凹质感 */
.XR_top .xrg-base{gap:calc(8*var(--u));margin:0 calc(14*var(--u));padding:calc(10*var(--u)) calc(10*var(--u)) calc(10*var(--u)) calc(12*var(--u));border:calc(2*var(--u)) solid transparent;border-radius:calc(14*var(--u));
  background:linear-gradient(180deg,#fffaf0 0%,#ffefcb 100%) padding-box,linear-gradient(180deg,#fff3bd,#e0a032 55%,#b8700c) border-box;
  box-shadow:0 calc(3*var(--u)) calc(8*var(--u)) rgba(60,0,4,.45),inset 0 calc(-3*var(--u)) calc(6*var(--u)) rgba(214,140,40,.18);}
.XR_top .xr-ico--pad{width:calc(38*var(--u));height:calc(38*var(--u));box-shadow:0 0 0 calc(2*var(--u)) #fff,0 0 0 calc(3.5*var(--u)) #e6ad44,0 calc(2*var(--u)) calc(6*var(--u)) rgba(120,60,0,.35);}
.XR_top .xrg-baseInfo{flex:none;gap:calc(3*var(--u));}
.XR_top .xrg-baseInfo b{padding-right:calc(3*var(--u));font-size:calc(18*var(--u));color:transparent;background:linear-gradient(180deg,#f2552a,#b8160c);-webkit-background-clip:text;background-clip:text;}
.XR_top .xrg-baseInfo span{align-self:flex-start;padding:calc(2*var(--u)) calc(8*var(--u));border-radius:999px;font-size:calc(11*var(--u));font-weight:800;color:#8a4a10;background:rgba(224,160,50,.2);box-shadow:inset 0 0 0 calc(1*var(--u)) rgba(200,130,30,.35);}
.XR_top .xrg-vline{width:calc(1*var(--u));margin:calc(4*var(--u)) calc(2*var(--u));background:linear-gradient(180deg,transparent,#d99a3c 30%,#d99a3c 70%,transparent);}
.XR_top .xrg-baseAmt{min-width:0;overflow:hidden;gap:calc(4*var(--u));}
.XR_top .xrg-baseAmt .xr-ico{width:calc(24*var(--u));height:calc(24*var(--u));filter:drop-shadow(0 calc(1*var(--u)) calc(1*var(--u)) rgba(120,60,0,.4));}
.XR_top .xrg-baseAmt b{padding-right:calc(4*var(--u));font-size:calc(22*var(--u));color:transparent;background:linear-gradient(180deg,#e8301e,#a80c10);-webkit-background-clip:text;background-clip:text;}
.XR_top .xrt-empty{margin:0 calc(14*var(--u));}
/* 游戏图示：金框、内光、标签缎带 */
.XR_top .xrg-row{gap:calc(12*var(--u));padding:calc(20*var(--u)) calc(14*var(--u)) calc(4*var(--u));scroll-padding-inline:calc(14*var(--u));}
.XR_top .xrg-item{width:calc(90*var(--u));}
.XR_top .xrg-img{position:relative;border-radius:calc(12*var(--u));border:calc(2*var(--u)) solid transparent;
  background-origin:border-box;box-shadow:0 0 0 calc(2*var(--u)) #f2c35b,0 0 0 calc(3.5*var(--u)) rgba(110,10,16,.9),0 calc(5*var(--u)) calc(10*var(--u)) rgba(0,0,0,.5);}
.XR_top .xrg-img::after{content:"";position:absolute;inset:0;border-radius:inherit;background:linear-gradient(160deg,rgba(255,255,255,.28) 0%,transparent 35%,transparent 70%,rgba(0,0,0,.25) 100%);}
.XR_top .xrg-flame{left:calc(-6*var(--u));top:calc(-8*var(--u));min-width:0;padding:calc(4*var(--u)) calc(14*var(--u)) calc(4*var(--u)) calc(8*var(--u));border-radius:calc(4*var(--u)) 0 0 calc(4*var(--u));
  clip-path:polygon(0 0,100% 0,calc(100% - 8*var(--u)) 50%,100% 100%,0 100%);background:linear-gradient(180deg,#ff9a3c 0%,#f2381e 55%,#b8100f 100%);box-shadow:none;
  filter:drop-shadow(0 calc(2*var(--u)) calc(2*var(--u)) rgba(0,0,0,.45));}
.XR_top .xrg-flame::after{content:"";position:absolute;left:0;bottom:calc(-5*var(--u));width:calc(6*var(--u));height:calc(5*var(--u));background:#7a0608;clip-path:polygon(100% 0,0 0,100% 100%);}
.XR_top .xrg-flame b{font-size:calc(15*var(--u));}

/* ---------- 精简：降低高度、内容内缩、More VIP Rebate 缩小 ---------- */
.XR_top{padding:calc(12*var(--u)) 0 calc(12*var(--u));}
.XR_top .xrt-head{height:calc(46*var(--u));gap:calc(8*var(--u));padding:0 calc(18*var(--u)) calc(4*var(--u));}
.XR_top .xrv-ava{width:calc(42*var(--u));height:calc(42*var(--u));}
.XR_top .xrv-ava::before{inset:calc(-2.5*var(--u));}
.XR_top .xrv-crown{top:calc(-13*var(--u));font-size:calc(15*var(--u));}
.XR_top .xrv-lv{gap:calc(3*var(--u));min-width:0;}
.XR_top .xrv-lvTitle{font-size:calc(10.5*var(--u));letter-spacing:.01em;text-transform:none;}
.XR_top .xrv-lvBig{font-size:calc(16*var(--u));padding:calc(3*var(--u)) calc(12*var(--u)) calc(3*var(--u)) calc(9*var(--u));}
.XR_top .xrt-more{height:calc(26*var(--u));padding:0 calc(4*var(--u)) 0 calc(10*var(--u));gap:calc(4*var(--u));font-size:calc(10.5*var(--u));margin-left:calc(6*var(--u));}
.XR_top .xrt-more b{width:calc(16*var(--u));height:calc(16*var(--u));font-size:calc(12*var(--u));}
.XR_top .xrt-back{width:calc(26*var(--u));height:calc(26*var(--u));font-size:calc(17*var(--u));}
.XR_top .xrt-chip{height:calc(26*var(--u));padding:0 calc(9*var(--u));font-size:calc(12*var(--u));}
.XR_top .xrt-chips{padding-top:calc(8*var(--u));}
.xrt-orn{height:calc(10*var(--u));margin:0 calc(22*var(--u)) calc(8*var(--u));}
.xrt-orn i{font-size:calc(10*var(--u));}
.XR_top .xrg-base{margin:0 calc(18*var(--u));padding:calc(7*var(--u)) calc(10*var(--u));gap:calc(7*var(--u));border-radius:calc(12*var(--u));}
.XR_top .xr-ico--pad{width:calc(32*var(--u));height:calc(32*var(--u));}
.XR_top .xrg-baseInfo{gap:calc(2*var(--u));}
.XR_top .xrg-baseInfo b{font-size:calc(16*var(--u));}
.XR_top .xrg-baseInfo span{font-size:calc(10*var(--u));padding:calc(1*var(--u)) calc(7*var(--u));}
.XR_top .xrg-baseAmt .xr-ico{width:calc(20*var(--u));height:calc(20*var(--u));}
.XR_top .xrg-baseAmt b{font-size:calc(19*var(--u));}
.XR_top .xrt-empty{margin:0 calc(18*var(--u));height:calc(50*var(--u));}
.XR_top .xrg-row{gap:calc(10*var(--u));padding:calc(16*var(--u)) calc(18*var(--u)) calc(2*var(--u));scroll-padding-inline:calc(18*var(--u));}
.XR_top .xrg-item{width:calc(74*var(--u));}
.XR_top .xrg-img{border-radius:calc(10*var(--u));}
.XR_top .xrg-flame{left:calc(-5*var(--u));top:calc(-4*var(--u));padding:calc(4*var(--u)) calc(13*var(--u)) calc(4*var(--u)) calc(7*var(--u));}
.XR_top .xrg-flame b{font-size:calc(13*var(--u));}
.XR_top .xrg-flame i{font-size:calc(9*var(--u));}
.xrt-holly{width:calc(46*var(--u));height:calc(34*var(--u));left:calc(-8*var(--u));top:calc(-12*var(--u));}
'''
rep('</style>', CSS + '</style>')
rep('</style>', EXTRA_TOP + '</style>')



# ---------------- JS ----------------
rep("const BOMB_TASKS=[{lv:1,cond:'bet',goal:200,reward:3},{lv:2,cond:'dep',goal:200,reward:5,trigger:true},{lv:3,cond:'bet',goal:1000,reward:12,trigger:true},\n  {lv:4,cond:'bet',goal:5000,reward:30},{lv:5,cond:'dep',goal:1000,reward:20},{lv:6,cond:'bet',goal:8000,reward:88}];",
    "/* 新活动：每日任务只显示「投注」任务（不含充值任务） */\nconst BOMB_TASKS=[{lv:1,cond:'bet',goal:200,reward:3},{lv:2,cond:'bet',goal:1000,reward:8,trigger:true},{lv:3,cond:'bet',goal:3000,reward:20,trigger:true},\n  {lv:4,cond:'bet',goal:5000,reward:30},{lv:5,cond:'bet',goal:8000,reward:50},{lv:6,cond:'bet',goal:15000,reward:88}];")

rep("const INIT={dayBet:3200,dayDep:1000,bombClaimed:{1:{amt:3}},",
    "const INIT={catBet:{today:{slot:13403,live:2500,sport:0,mini:800},yday:{slot:8200,live:5000,sport:1200,mini:0}},dayBet:3200,dayDep:0,bombClaimed:{1:{amt:3}},")

# 看板已移除：金币改为往上飞出画面（飞向顶栏）；renderBoard 不再使用
rep("function renderBoard(){ $('#boardCash').innerHTML=", "function renderBoard(){ if(!$('#boardCash')) return; $('#boardCash').innerHTML=")
rep("  const tr=$('#boardCash').getBoundingClientRect();\n  const tx=Math.min(Math.max(tr.left+tr.width-40,16),innerWidth-16), ty=tr.bottom<0||tr.top>innerHeight?-30:tr.top+tr.height/2;",
    "  /* 新活动：看板已移除，金币自按钮往上飞出画面（示意入帐钱包） */\n  const tx=Math.min(innerWidth-40,cx+60), ty=-30;")

# 跑马灯已移除：renderTicker 防呆
rep("function renderTicker(){ const box=$('.M_claimTicker'); box.hidden=!TICKS.length;",
    "function renderTicker(){ const box=$('.M_claimTicker'); if(!box) return; box.hidden=!TICKS.length;")
rep("function sim(){ if(!$('#simState')) return; $('#simTick').textContent='领取播报：'+(TICKS.length?'有资料':'无资料'); ",
    "function sim(){ if(!$('#simState')) return; ")
rep("`今日有效投注（已套比例）${int(S.dayBet)}｜今日充值 ${int(S.dayDep)}｜",
    "`今日有效投注（已套比例，每日任务用）${int(S.dayBet)}｜")

NEWJS = r'''
/* =====================================================================
   新活动：返水区块（示范资料；实际依平台既有 VIP 返水／游戏返水数据）
   ===================================================================== */
const XR_LV=4, XR_VIP='VIP'+XR_LV;   // 账号目前 VIP 等级（示意）
let XR_MORE=false, XR_SEL=XR_LV;   // More VIP Rebate 检视状态、选取的等级
/* 新消费活动：依 VIP 等级 × Slot／Live／Sport／Mini 各别配置返水 %（null＝该等级未配置）（示意）
   → 上方「Base X% All Games」＝该等级四类中的「最高」返水比例 */
const XR_EVT_LEVELS=[
  {slot:1.0,live:0.5,sport:0.3,mini:0.5},{slot:1.5,live:0.8,sport:0.5,mini:1.0},{slot:2.5,live:1.0,sport:0.5,mini:1.5},{slot:4.0,live:1.5,sport:0.8,mini:2.0},
  {slot:6.5,live:2.0,sport:1.0,mini:3.0},{slot:7.0,live:2.5,sport:1.2,mini:3.5},{slot:7.5,live:3.0,sport:1.5,mini:4.0},{slot:8.0,live:3.5,sport:1.8,mini:4.5},
  {slot:8.5,live:4.0,sport:2.0,mini:5.0},{slot:9.0,live:4.5,sport:2.2,mini:5.5},null];
const evtMax=lv=>{ const e=XR_EVT_LEVELS[lv]; return e?Math.max(e.slot,e.live,e.sport,e.mini):null; };
/* vip返水加码活动：可同时开启多个；各自依 VIP 等级配置 1 个返水 %，并各自勾选「可以参与活动游戏」（games:'all'＝全部示意游戏）（示意）
   → 游戏图示徽章＝包含该游戏、且开启中的 vip返水加码活动的返水比例「加总」 */
const XR_BOOSTS=[
  {name:'vip返水加码活动 A（OKF-2311）',on:true,rate:[0.5,1.0,2.0,3.5,7.0,8.0,9.0,10.0,11.0,12.0,0],games:'all'},
  {name:'vip返水加码活动 B',on:true,rate:[0,0.5,1.0,2.0,6.5,7.0,7.5,8.0,8.5,9.0,0],games:['superwin','romax','supergems','megaace']}];
const inBoost=(b,g)=>b.games==='all'||b.games.includes(g.k);
const gameRate=g=>Math.round(XR_BOOSTS.reduce((a,b)=>a+(b.on&&inBoost(b,g)?b.rate[XR_LV]||0:0),0)*10)/10;
/* 类型返水表：表头各别显示（vip返水加码＋新消费活动）
   · vip＝开启中 vip返水加码活动比例加总（待确认：加码活动只算勾选游戏）；evt＝新消费活动该类型比例
   · 返水奖金＝该类型投注 ×（vip＋evt）（示意） */
const vipRate=()=>Math.round(XR_BOOSTS.reduce((a,b)=>a+(b.on?b.rate[XR_LV]||0:0),0)*10)/10;
const XR_CATS=['slot','live','sport','mini'].map(k=>({k,n:{slot:'Slot',live:'Live',sport:'Sport',mini:'Mini'}[k],evt:(XR_EVT_LEVELS[XR_LV]||{})[k]||0}));
const catRate=c=>Math.round((vipRate()+c.evt)*10)/10;
/* 游戏图示（各 vip返水加码活动「可以参与活动游戏」的联集） */
const XR_GAMES_ALL=[
  {k:'superwin',n:'Super Win',img:'data:image/webp;base64,__superwin__',cat:'slot'},
  {k:'romax',n:'Roma X',img:'data:image/webp;base64,__romax__',cat:'slot'},
  {k:'supergems',n:'Super Gems',img:'data:image/webp;base64,__supergems__',cat:'slot'},
  {k:'crystal777',n:'Crystal 777 Deluxe',img:'data:image/webp;base64,__crystal777__',cat:'slot'},
  {k:'dropball',n:'Dropball',img:'data:image/webp;base64,__dropball__',cat:'mini'},
  {k:'megaace',n:'Mega Ace',img:'data:image/webp;base64,__megaace__',cat:'slot'}];
let XR_TAB='today';   // 日期页签：today＝今日投注（明日 1:00 AM 派发）；yday＝昨日投注（今日 1:00 AM 已派发）。预设 today
const tabDay=()=>XR_TAB;
const pct=v=>v.toFixed(1)+'%';
const xrBonus=(day,c)=>Math.floor(S.catBet[day][c.k]*catRate(c)+1e-6)/100;
function renderRebate(){
  /* 返水 Cash＝vip返水加码＋新消费活动（不含每日挑战活动）
     · Today：依今日投注（持续更新，明日 1:00 AM 派发）；Yesterday：依昨日投注（今日 1:00 AM 已派发）
     · Base 金额＝新消费活动部分（今日各类型投注 × 该类型新消费活动比例） */
  const d=tabDay(), sum=XR_CATS.reduce((a,c)=>a+xrBonus(d,c),0);
  const evtPart=XR_CATS.reduce((a,c)=>a+Math.floor(S.catBet.today[c.k]*c.evt+1e-6)/100,0);
  
  renderTop(evtPart);
  /* 游戏图示：单行、左右滑动；只显示返水比例徽章（不显示返水金额） */
  const games=XR_GAMES_ALL.filter(g=>gameRate(g)>0);   // 只显示有开启中加码活动的游戏
  $('#xrGames').innerHTML=games.map(g=>`<div class="xrg-item" role="listitem" aria-label="${g.n} · ${pct(gameRate(g))}">
      <span class="xrg-flame"><b>${gameRate(g).toFixed(1)}</b><i>%</i></span>
      <span class="xrg-img" style="background-image:url('${g.img}')"></span></div>`).join('');
  renderCat();
  /* 日期页签：只切换返水奖励区块内的派发状态与说明 */
  $$('[data-xr-tab]').forEach(el=>{ el.hidden=el.dataset.xrTab!==XR_TAB; });
  $$('.xrp-tab').forEach(b=>{ const on=b.dataset.tab===XR_TAB; b.classList.toggle('is-on',on); b.setAttribute('aria-selected',on); });
}
/* 原型控制：切换 vip返水加码活动 B 开启／关闭（示范复数加码活动时徽章比例加总） */
$$('[data-sim="boostB"]').forEach(b=>b.addEventListener('click',()=>{ const B=XR_BOOSTS[1]; B.on=!B.on; b.textContent=`vip返水加码活动 B：${B.on?'开启中':'已关闭'}`;
  toast(B.on?'vip返水加码活动 B 开启：Super Win／Roma X／Super Gems／Mega Ace 徽章＝A＋B 加总':'vip返水加码活动 B 关闭：徽章只剩 A 的比例'); renderRebate(); }));
/* ⓪ 最上方：目前 VIP＋Base（新消费活动四类最高比例）；More VIP Rebate 检视其他等级（同测试站 Rebate Zone：金额显示「-」，未配置等级不显示 Base 列） */
function renderTop(evtPart){
  $('#xrAva').style.backgroundImage=`url('${AV_FIXED}')`;
  $('#xrVip').textContent=XR_VIP;
  $('#xrHeadMine').hidden=XR_MORE; $('#xrHeadMore').hidden=!XR_MORE; $('#xrMore').setAttribute('aria-expanded',XR_MORE);
  $('#xrChips').innerHTML=XR_EVT_LEVELS.map((v,i)=>`<button class="xrt-chip${i===XR_SEL?' is-on':''}${i===XR_LV?' is-me':''}" role="tab" aria-selected="${i===XR_SEL}" data-lv="${i}"${i===XR_LV?' title="Current VIP level"':''}>VIP${i}</button>`).join('');
  const rate=evtMax(XR_MORE?XR_SEL:XR_LV), none=rate==null;   // Base＝新消费活动四类最高比例
  $('#xrBase').hidden=none; $('#xrBaseEmpty').hidden=!none;
  if(!none){ $('#xrBaseRate').textContent=`Base ${rate.toFixed(1)} %`; $('#xrBaseAmt').textContent=XR_MORE?'-':money2(evtPart);
    /* 金额过长时自动缩小字级，避免超出 Base 列 */
    const el=$('#xrBaseAmt'), box=el.parentElement; el.style.fontSize=''; let f=19; while(box.scrollWidth>box.clientWidth+1&&f>12){ f--; el.style.fontSize=`calc(${f}*var(--u))`; } }
}
$('#xrMore').addEventListener('click',()=>{ XR_MORE=true; XR_SEL=XR_LV; renderRebate(); const on=$('.xrt-chip.is-on'); on&&on.scrollIntoView({inline:'center',block:'nearest'}); $('#xrBack').focus(); });
$('#xrBack').addEventListener('click',()=>{ XR_MORE=false; XR_SEL=XR_LV; renderRebate(); $('#xrMore').focus(); });
$('#xrChips').addEventListener('click',e=>{ const b=e.target.closest('.xrt-chip'); if(!b) return; XR_SEL=+b.dataset.lv; const sl=$('#xrChips').scrollLeft; renderRebate(); $('#xrChips').scrollLeft=sl; });
function renderCat(){
  const d=tabDay(), bet=S.catBet[d], tb=XR_CATS.reduce((a,c)=>a+bet[c.k],0), bs=XR_CATS.map(c=>xrBonus(d,c)), tbs=bs.reduce((a,b)=>a+b,0);
  const p0=n=>'₱'+int(Math.floor(n));
  $('#xrTbl').innerHTML=`<thead><tr><th scope="col">Category</th><th scope="col" class="xrc-total">Total</th>${XR_CATS.map(c=>`<th scope="col">${c.n}<small>(${pct(vipRate())}+${pct(c.evt)})</small></th>`).join('')}</tr></thead>
    <tbody><tr><th scope="row">Betted ${d==='today'?'Today':'Yesterday'}<br>(Rebate%)</th><td class="is-total xrc-total">${p0(tb)}</td>${XR_CATS.map(c=>`<td>${p0(bet[c.k])}<small>(${pct(catRate(c))})</small></td>`).join('')}</tr></tbody>`;
  /* 后台「新消费活动」「vip返水加码活动」皆无充值奖励设定 → 不显示 Cashback Bonus 列 */
}
$$('.xrp-tab').forEach(b=>b.addEventListener('click',()=>{ if(XR_TAB===b.dataset.tab) return; XR_TAB=b.dataset.tab; renderRebate(); }));
/* 游戏列滑到底时取消右侧淡出 */
$('#xrGames').addEventListener('scroll',e=>{ const r=e.currentTarget; r.classList.toggle('is-end',r.scrollLeft+r.clientWidth>=r.scrollWidth-4); },{passive:true});
/* 奖励到帐倒数：距离 UTC+8 下一个 01:00 */
function tickArrive(){ const DAY=86400000, now=(Date.now()+8*3600000)%DAY, tgt=3600000; let t=Math.floor(((tgt-now+DAY)%DAY||DAY)/1000);
  $('#xrArrive').textContent=[Math.floor(t/3600),Math.floor(t%3600/60),t%60].map(x=>String(x).padStart(2,'0')).join(':'); }
tickArrive(); setInterval(tickArrive,1000);
'''
for k, v in G.items():
    NEWJS = NEWJS.replace(f'__{k}__', v)

rep("function renderAll(){ renderBoard(); renderBomb(); renderReclaim(); sim(); }",
    NEWJS + "function renderAll(){ renderBoard(); renderRebate(); renderBomb(); renderReclaim(); sim(); }")

# 模拟投注：同时累计各游戏类型「今日」实际投注
rep("  if(k.startsWith('bet-')){ const g=k.slice(4), add=Math.floor(10000*BET_RATIO[g]/100); S.dayBet+=add;\n    toast(`模拟 ${g==='slot'?'Slot':'Sport'} 投注 10,000 × ${BET_RATIO[g]}% → 计入 ${int(add)}（实际以会员游戏报表为数据源）`); }",
    "  if(k.startsWith('bet-')){ const g=k.slice(4), add=Math.floor(10000*BET_RATIO[g]/100); S.dayBet+=add; S.catBet.today[g]+=10000;\n    toast(`模拟 ${({slot:'Slot',live:'Live',sport:'Sport',mini:'Mini'})[g]} 投注 10,000：每日任务计入 ${int(add)}（×${BET_RATIO[g]}%）；类型返水表 +10,000`); }")
rep("    S.dayBet=0; S.dayDep=0; S.bombClaimed={}; S.chAssign={};\n",
    "    S.dayBet=0; S.dayDep=0; S.bombClaimed={}; S.chAssign={};\n    S.catBet={yday:S.catBet.today,today:{slot:0,live:0,sport:0,mini:0}};   // 今日投注转为昨日\n")
rep("  if(k==='tick'){ TICKS=TICKS.length?[]:TICK_SRC.slice(0,50); renderTicker(); toast(TICKS.length?'领取播报：有资料（取前 50 笔、每笔 0.8 秒上滚；头像固定）':'领取播报：无资料 → 不显示播报栏'); }\n", '')

open(p_out, 'w', encoding='utf-8').write(s)
print('ok', len(s))
