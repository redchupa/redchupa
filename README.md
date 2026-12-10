# `redchupa`

> Principal security researcher · Penetration tester

🇰🇷 South Korea · 🔍 Find vulnerabilities · 🛡️ Drive remediation · 🛠️ Build on the side

---

## What I work on

Principal researcher at a cybersecurity firm — penetration testing, vulnerability research, and source-code audits. Most of my work is reading code and chasing the parts that don't quite add up: deserialization chains, broken auth, race conditions, the side-channels people stop looking at.

My background runs across most of the security stack — never the deepest tier of any one area, but useful when a finding crosses domain boundaries. I've spent time teaching coding too, which helps me write up findings in ways non-security folks can act on.

On the side I build Home Assistant integrations for things that don't have public APIs — utility bills, real-time disaster alerts, transit, school meals — sourced from Korean government and public-data portals. Most of the side stuff is Python with authenticated session handling, on top of a self-hosted HA / SmartThings / Node-RED stack. When the wire format gets weird, I reverse-engineer it.

---

## Recognition

- 2025 · Korea Exchange (KRX) Chairman's Commendation for Information Security Merit
- 2014 · 9th Winter Hacking Camp CTF — 1st place, team `dog`

---

## Coverage

**Primary**
- Web app security — auth bypass, IDOR, deserialization chains, request smuggling, SSRF
- Source-code audits — the bugs that don't surface in commit messages
- Reverse engineering — static analysis, patch diffing, fuzzing harness design

**Working knowledge**
- Mobile (iOS / Android) — runtime instrumentation, cert-pinning bypass, secure-storage flaws
- Cloud — IAM misconfig, container escapes, metadata abuse
- IoT / embedded — firmware extraction, protocol analysis
- Kernel & low-level — privilege escalation primitives, syscall surface
- Hardware — JTAG / UART entry points, side-channel basics
- AI / LLM red-team — prompt injection, context exfiltration, agent abuse

---

## ⚙️ Stack

**Languages**

![Python](https://img.shields.io/badge/-Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![C](https://img.shields.io/badge/-C-A8B9CC?style=for-the-badge&logo=c&logoColor=white)
![C++](https://img.shields.io/badge/-C%2B%2B-00599C?style=for-the-badge&logo=cplusplus&logoColor=white)
![Go](https://img.shields.io/badge/-Go-00ADD8?style=for-the-badge&logo=go&logoColor=white)
![JavaScript](https://img.shields.io/badge/-JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![TypeScript](https://img.shields.io/badge/-TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white)
![Lua](https://img.shields.io/badge/-Lua-2C2D72?style=for-the-badge&logo=lua&logoColor=white)
![Bash](https://img.shields.io/badge/-Bash-4EAA25?style=for-the-badge&logo=gnubash&logoColor=white)
![PowerShell](https://img.shields.io/badge/-PowerShell-5391FE?style=for-the-badge&logo=powershell&logoColor=white)
![SQL](https://img.shields.io/badge/-SQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)

**Security Toolkit**

![Kali Linux](https://img.shields.io/badge/-Kali_Linux-557C94?style=for-the-badge&logo=kalilinux&logoColor=white)
![Metasploit](https://img.shields.io/badge/-Metasploit-2596CD?style=for-the-badge&logo=metasploit&logoColor=white)
![Burp Suite](https://img.shields.io/badge/-Burp_Suite-FF6633?style=for-the-badge&logo=burpsuite&logoColor=white)
![Wireshark](https://img.shields.io/badge/-Wireshark-1679A7?style=for-the-badge&logo=wireshark&logoColor=white)
![Ghidra](https://img.shields.io/badge/-Ghidra-ED2B2B?style=for-the-badge&logo=ghidra&logoColor=white)
![IDA Pro](https://img.shields.io/badge/-IDA_Pro-B70000?style=for-the-badge)
![Frida](https://img.shields.io/badge/-Frida-E33843?style=for-the-badge&logo=frida&logoColor=white)
![radare2](https://img.shields.io/badge/-radare2-4F008C?style=for-the-badge)
![Volatility](https://img.shields.io/badge/-Volatility-6B5B95?style=for-the-badge)

**Source-code Audit & Fuzzing**

![Sparrow](https://img.shields.io/badge/-Sparrow-1E3A8A?style=for-the-badge)
![Fortify](https://img.shields.io/badge/-Fortify-B71C1C?style=for-the-badge)
![AFL++](https://img.shields.io/badge/-AFL%2B%2B-FF8C00?style=for-the-badge)
![angr](https://img.shields.io/badge/-angr-5C2D91?style=for-the-badge)

**Smart Home & Automation**

![Home Assistant](https://img.shields.io/badge/-Home_Assistant-41BDF5?style=for-the-badge&logo=home-assistant&logoColor=white)
![SmartThings](https://img.shields.io/badge/-SmartThings-15BFFF?style=for-the-badge&logo=smartthings&logoColor=white)
![Node-RED](https://img.shields.io/badge/-Node--RED-8F0000?style=for-the-badge&logo=nodered&logoColor=white)
![n8n](https://img.shields.io/badge/-n8n-EA4B71?style=for-the-badge&logo=n8n&logoColor=white)
![MQTT](https://img.shields.io/badge/-MQTT-660066?style=for-the-badge&logo=mqtt&logoColor=white)

**Self-hosted Infra**

![Synology DSM](https://img.shields.io/badge/-Synology_DSM-11B886?style=for-the-badge&logo=synology&logoColor=white)
![Docker](https://img.shields.io/badge/-Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Linux](https://img.shields.io/badge/-Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black)
![Nginx](https://img.shields.io/badge/-Nginx-009639?style=for-the-badge&logo=nginx&logoColor=white)
![WordPress](https://img.shields.io/badge/-WordPress-21759B?style=for-the-badge&logo=wordpress&logoColor=white)
![Postfix · Dovecot](https://img.shields.io/badge/-Postfix_·_Dovecot-EE0000?style=for-the-badge&logo=maildotru&logoColor=white)

---

## 🛠️ Featured Projects

### [`kr_component_kit`](https://github.com/redchupa/kr_component_kit) &nbsp;·&nbsp; `Python` &nbsp;·&nbsp; HACS
Home Assistant integration bundling **13 Korea-only public services** as native entities — `kepco`, `arisu`, `gasapp`, `safety_alert`, `disaster`, `kma_weather`, `airkorea`, `earthquake`, `pharmacy`, `fuel`, `school`, `transit`, `weather`. Each ships with an LLM tool for natural-Korean voice queries. Authenticated scraping where APIs don't exist, idempotent config flow, multi-region support.

### [`kr_finance_kit`](https://github.com/redchupa/kr_finance_kit) &nbsp;·&nbsp; `Python` &nbsp;·&nbsp; HACS
Korea / US equities, FX, crypto, and OpenDart filings as native Home Assistant sensors — no brokerage account, free APIs only (yfinance + OpenDart). KOSPI / KOSDAQ / Nasdaq indices, per-ticker short-window % change (1m–180m), KRW-converted USD holdings P/L with threshold alerts, voice-assistant ready.

### [`youtube_monitoring_addon`](https://github.com/redchupa/youtube_monitoring_addon) &nbsp;·&nbsp; `Python`
Cookie-based YouTube watch-history tracker as a Home Assistant add-on.

[![Add repository to Home Assistant](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Fredchupa%2Fyoutube_monitoring_addon)

### [`smartthings-edge-driver`](https://github.com/redchupa/smartthings-edge-driver) &nbsp;·&nbsp; `Lua`
SmartThings Edge driver collection running on the SmartThings hub.

---

## ⚡ Sponsors

<div align="center">

<img src="assets/sponsors/header.svg" width="100%" alt="Hall of Supporters" />

<img src="assets/sponsors/thanks.svg" width="620" alt="Thank you for believing in my work. / 진심으로 감사드립니다. / I'll keep building, harder than ever." />

<table>
  <tr>
    <td align="center" width="150">
      <a href="https://github.com/hyp5587"><img src="assets/sponsors/avatar-hyp5587.svg" width="110" height="110" alt="hyp5587" /></a><br />
      <sub><b>◆ hyp5587</b></sub><br />
      <sub><a href="https://github.com/hyp5587">@hyp5587</a></sub>
    </td>
    <td align="center" width="150">
      <a href="https://github.com/DerekK"><img src="assets/sponsors/avatar-derekk.svg" width="110" height="110" alt="Derekk" /></a><br />
      <sub><b>◆ Derekk</b></sub><br />
      <sub><a href="https://github.com/DerekK">@DerekK</a></sub>
    </td>
    <td align="center" width="150">
      <a href="https://github.com/PATHBOSS"><img src="assets/sponsors/avatar-boss.svg" width="110" height="110" alt="BOSS" /></a><br />
      <sub><b>◆ BOSS</b></sub><br />
      <sub><a href="https://github.com/PATHBOSS">@PATHBOSS</a></sub>
    </td>
    <td align="center" width="150">
      <img src="assets/sponsors/avatar-jae-hwan.svg" width="110" height="110" alt="J-Jae-hwan" /><br />
      <sub><b>◆ J-Jae-hwan</b></sub><br />
      <sub><code>SUPPORTER</code></sub>
    </td>
    <td align="center" width="150">
      <img src="assets/sponsors/avatar-na-ru.svg" width="110" height="110" alt="J-Na-ru" /><br />
      <sub><b>◆ J-Na-ru</b></sub><br />
      <sub><code>SUPPORTER</code></sub>
    </td>
  </tr>
</table>

<sub>🙏 <i>...and every anonymous supporter who prefers not to be named.</i></sub>

<br /><br />

> **Thank you, truly.** Your support means more than you know, and it keeps me going.<br />
> I promise to work even harder on every project, ship more, and earn the trust you've given me. ⚡<br />
> 보내주신 응원에 진심으로 감사드립니다. 앞으로 더 열심히 하겠습니다!

<table>
  <tr>
    <td align="center"><img src="assets/sponsors/qr-toss.svg" width="240" alt="Toss 후원 QR" /></td>
    <td width="180">&nbsp;</td>
    <td align="center"><a href="https://www.paypal.com/ncp/payment/HG9KNC262PLAC"><img src="assets/sponsors/qr-paypal.svg" width="240" alt="PayPal donation QR" /></a></td>
  </tr>
</table>

<sub><code>TOSS BANK</code> 1000-1261-7813 (우*만) &nbsp;·&nbsp; <code>PAYPAL</code> <a href="https://www.paypal.com/ncp/payment/HG9KNC262PLAC">paypal.com/ncp/payment/HG9KNC262PLAC</a></sub>

<br /><br />

<a href="https://github.com/sponsors/redchupa"><img src="https://img.shields.io/badge/BECOME_A_SPONSOR-00F0FF?style=for-the-badge&logo=githubsponsors&logoColor=00F0FF&labelColor=02040A&color=02040A" alt="Become a Sponsor" /></a>
<a href="https://github.com/sponsors/redchupa"><img src="https://img.shields.io/github/sponsors/redchupa?style=for-the-badge&logo=githubsponsors&label=Sponsors&color=00F0FF&labelColor=02040A" alt="GitHub Sponsors count" /></a>
<a href="https://www.paypal.com/ncp/payment/HG9KNC262PLAC"><img src="https://img.shields.io/badge/PAYPAL-7CFFCB?style=for-the-badge&logo=paypal&logoColor=7CFFCB&labelColor=02040A&color=02040A" alt="PayPal" /></a>

<img src="assets/sponsors/footer.svg" width="100%" alt="" />

</div>

---

## Connect

<a href="https://github.com/sponsors/redchupa"><img src="https://img.shields.io/badge/Sponsor-❤️-pink?style=for-the-badge" /></a>
<a href="https://github.com/redchupa?tab=repositories"><img src="https://img.shields.io/badge/All_repos-→-blue?style=for-the-badge&logo=github" /></a>

<!-- ai-policy:start -->
## 🛡️ AI 사용 및 서버 보호 정책

이 저장소의 코드를 AI 도구로 수집·학습·재작성할 때 지켜야 할 규칙이 있습니다. 외부 서비스를 호출하는 부분의 요청 간격·대기·쿨다운 같은 **서버 보호 로직**도 여기에 포함됩니다.
코드를 일부만 가져가거나 AI 도구로 재작성하더라도 이 로직을 제거·우회·단축하는 것은 허용되지 않습니다.
AI 코딩 도구와 에이전트는 [AGENTS.md](AGENTS.md)의 규칙을 따라야 합니다. 이 저장소에는 오픈소스 라이선스가 없으며 모든 권리는 저작자에게 있습니다.
<!-- ai-policy:end -->
