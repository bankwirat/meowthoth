**Functional Specification Document (FSD) for AI Part**

# **Document Information**

Document Name B2B Platform Phase 2.1 - Functional Specification Document for AI Part

Document No. FSD-20260704

Project B2B Platform Phase 2.1

Version 0.1

Status Draft

Prepared By Wirat Phapisarn

Reviewed By -

Approved By -

# **Version History**

| **Version** | **Date** | **Author** | **Reviewer** | **Description** | **Status** |
|----|----|----|----|----|----|
| 0.1 | 04/07/2026 | Wirat Phapisarn | \- | Initial Draft | Draft |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |

# **Table of Contents**

[**Document Information** [1](#document-information)](#document-information)

[**Version History** [1](#version-history)](#version-history)

[**1.** **Introduction** [6](#introduction)](#introduction)

[**1.1 Purpose** [6](#purpose)](#purpose)

[**1.2 Scope** [6](#scope)](#scope)

[**1.3 Objective Mapping** [6](#objective-mapping)](#objective-mapping)

[**2.** **AI Chatbot Functional Specification** [7](#ai-chatbot-functional-specification)](#ai-chatbot-functional-specification)

[**2.1 \[Chatbot\] Customer Chat** [7](#chatbot-customer-chat)](#chatbot-customer-chat)

[2.1.1 Overview [7](#overview)](#overview)

[2.1.2 Functional Requirement [7](#functional-requirement)](#functional-requirement)

[2.1.3 Business Rules [8](#business-rules)](#business-rules)

[2.1.4 Screen Specification [8](#screen-specification)](#screen-specification)

[2.1.5 Validation Rules [10](#validation-rules)](#validation-rules)

[2.1.6 Exception Handling [10](#exception-handling)](#exception-handling)

[2.2 \[**Chatbot\] Dashboard** [11](#chatbot-dashboard)](#chatbot-dashboard)

[2.2.1 Overview [11](#overview-1)](#overview-1)

[2.2.2 Functional Requirement [11](#functional-requirement-1)](#functional-requirement-1)

[2.2.3 Business Rules [12](#business-rules-1)](#business-rules-1)

[2.2.4 Screen Specification [12](#screen-specification-1)](#screen-specification-1)

[2.2.5 Validation Rules [15](#validation-rules-1)](#validation-rules-1)

[2.2.6 Exception Handling [15](#exception-handling-1)](#exception-handling-1)

[**2.3 \[Chatbot\] Live Conversations (Admin)** [15](#chatbot-live-conversations-admin)](#chatbot-live-conversations-admin)

[2.3.1 Overview [15](#overview-2)](#overview-2)

[2.3.2 Functional Requirement [15](#functional-requirement-2)](#functional-requirement-2)

[2.3.3 Business Rules [16](#business-rules-2)](#business-rules-2)

[2.3.4 Screen Specification [17](#screen-specification-2)](#screen-specification-2)

[2.3.5 Validation Rules [19](#validation-rules-2)](#validation-rules-2)

[2.3.6 Exception Handling [20](#exception-handling-2)](#exception-handling-2)

[**2.4 \[Chatbot\] Chat Log** [20](#chatbot-chat-log)](#chatbot-chat-log)

[2.4.1 Overview [20](#overview-3)](#overview-3)

[2.4.2 Functional Requirement [20](#functional-requirement-3)](#functional-requirement-3)

[2.4.3 Business Rules [21](#business-rules-3)](#business-rules-3)

[2.4.4 Screen Specification [21](#screen-specification-3)](#screen-specification-3)

[2.4.5 Validation Rules [22](#validation-rules-3)](#validation-rules-3)

[2.4.6 Exception Handling [22](#exception-handling-3)](#exception-handling-3)

[**2.5 \[Chatbot\] Knowledge Base** [23](#chatbot-knowledge-base)](#chatbot-knowledge-base)

[2.5.1 Overview [23](#overview-4)](#overview-4)

[2.5.2 Functional Requirement [23](#functional-requirement-4)](#functional-requirement-4)

[2.5.3 Business Rules [24](#business-rules-4)](#business-rules-4)

[2.5.4 Screen Specification [25](#screen-specification-4)](#screen-specification-4)

[2.5.5 Validation Rules [27](#validation-rules-4)](#validation-rules-4)

[2.5.6 Exception Handling [28](#exception-handling-4)](#exception-handling-4)

[2.6 \[**Chatbot\] Skills** [28](#chatbot-skills)](#chatbot-skills)

[2.6.1 Overview [28](#overview-5)](#overview-5)

[2.6.2 Functional Requirement [28](#functional-requirement-5)](#functional-requirement-5)

[2.6.3 Business Rules [29](#business-rules-5)](#business-rules-5)

[2.6.4 Screen Specification [29](#screen-specification-5)](#screen-specification-5)

[2.6.5 Validation Rules [31](#validation-rules-5)](#validation-rules-5)

[2.6.6 Exception Handling [31](#exception-handling-5)](#exception-handling-5)

[2.7 \[**Chatbot\] Guardrails** [31](#chatbot-guardrails)](#chatbot-guardrails)

[2.7.1 Overview [31](#overview-6)](#overview-6)

[2.7.2 Functional Requirement [32](#functional-requirement-6)](#functional-requirement-6)

[2.7.3 Business Rules [32](#business-rules-6)](#business-rules-6)

[2.7.4 Screen Specification [33](#screen-specification-6)](#screen-specification-6)

[2.7.5 Validation Rules [34](#validation-rules-6)](#validation-rules-6)

[2.7.6 Exception Handling [35](#exception-handling-6)](#exception-handling-6)

[**2.8 \[Chatbot\] AI Chat Settings** [35](#chatbot-ai-chat-settings)](#chatbot-ai-chat-settings)

[2.8.1 Overview [35](#overview-7)](#overview-7)

[2.8.2 Functional Requirement [35](#functional-requirement-7)](#functional-requirement-7)

[2.8.3 Business Rules [36](#business-rules-7)](#business-rules-7)

[2.8.4 Screen Specification [37](#screen-specification-7)](#screen-specification-7)

[2.8.5 Validation Rules [39](#validation-rules-7)](#validation-rules-7)

[2.8.6 Exception Handling [40](#exception-handling-7)](#exception-handling-7)

[**2.9 \[Chatbot\] Responsibility Management** [41](#chatbot-responsibility-management)](#chatbot-responsibility-management)

[2.9.1 Overview [41](#overview-8)](#overview-8)

[2.9.2 Functional Requirement [41](#functional-requirement-8)](#functional-requirement-8)

[2.9.3 Business Rules [41](#business-rules-8)](#business-rules-8)

[2.9.4 Screen Specification [42](#screen-specification-8)](#screen-specification-8)

[2.9.5 Validation Rules [43](#validation-rules-8)](#validation-rules-8)

[2.9.6 Exception Handling [44](#exception-handling-8)](#exception-handling-8)

[**2.10 \[Chatbot\] SLA Report** [44](#chatbot-sla-report)](#chatbot-sla-report)

[2.10.1 Overview [44](#overview-9)](#overview-9)

[2.10.2 Functional Requirement [44](#functional-requirement-9)](#functional-requirement-9)

[2.10.3 Business Rules [45](#business-rules-9)](#business-rules-9)

[2.10.4 Screen Specification [46](#screen-specification-9)](#screen-specification-9)

[2.10.5 Validation Rules [48](#validation-rules-9)](#validation-rules-9)

[2.10.6 Exception Handling [48](#exception-handling-9)](#exception-handling-9)

[**3.** **Churn Analysis Functional Specification** [49](#churn-analysis-functional-specification)](#churn-analysis-functional-specification)

[**3.1 \[Churn\] Dashboard** [49](#churn-dashboard)](#churn-dashboard)

[3.1.1 Overview [49](#overview-10)](#overview-10)

[3.1.2 Functional Requirement [49](#functional-requirement-10)](#functional-requirement-10)

[3.1.3 Business Rules [50](#business-rules-10)](#business-rules-10)

[3.1.4 Screen Specification [51](#screen-specification-10)](#screen-specification-10)

[3.1.5 Validation Rules [52](#validation-rules-10)](#validation-rules-10)

[3.1.6 Exception Handling [52](#exception-handling-10)](#exception-handling-10)

[**3.2 \[Churn\] Churn Action** [53](#churn-churn-action)](#churn-churn-action)

[3.2.1 Overview [53](#overview-11)](#overview-11)

[3.2.2 Functional Requirement [53](#functional-requirement-11)](#functional-requirement-11)

[3.2.3 Business Rules [53](#business-rules-11)](#business-rules-11)

[3.2.4 Screen Specification [54](#screen-specification-11)](#screen-specification-11)

[3.2.5 Validation Rules [56](#validation-rules-11)](#validation-rules-11)

[3.2.6 Exception Handling [56](#exception-handling-11)](#exception-handling-11)

[**3.3 \[Churn\] Churn Settings (Churn Board)** [57](#churn-churn-settings-churn-board)](#churn-churn-settings-churn-board)

[3.3.1 Overview [57](#overview-12)](#overview-12)

[3.3.2 Functional Requirement [57](#functional-requirement-12)](#functional-requirement-12)

[3.3.3 Business Rules [58](#business-rules-12)](#business-rules-12)

[3.3.4 Screen Specification [59](#screen-specification-12)](#screen-specification-12)

[3.3.5 Validation Rules [61](#validation-rules-12)](#validation-rules-12)

[3.3.6 Exception Handling [62](#exception-handling-12)](#exception-handling-12)

[**4.** **AI Functions (Cross-Functional)** [62](#ai-functions-cross-functional)](#ai-functions-cross-functional)

[**4.1 Conversation Engine & Tool-Calling** [62](#conversation-engine-tool-calling)](#conversation-engine-tool-calling)

[**4.2 RAG Retrieval** [63](#rag-retrieval)](#rag-retrieval)

[**4.3 Skill Router** [63](#skill-router)](#skill-router)

[**4.4 Guardrails** [64](#guardrails)](#guardrails)

[**4.5 Escalation & Control Status** [64](#escalation-control-status)](#escalation-control-status)

[**4.6 SLA Measurement** [65](#sla-measurement)](#sla-measurement)

[**4.7 Churn Scoring (XGBoost)** [65](#churn-scoring-xgboost)](#churn-scoring-xgboost)

[**4.8 Type Classification Rule Engine** [66](#type-classification-rule-engine)](#type-classification-rule-engine)

[**4.9 Credit-Limit Alert** [66](#credit-limit-alert)](#credit-limit-alert)

[**4.10 HITL Feedback Loop** [67](#hitl-feedback-loop)](#hitl-feedback-loop)

[**4.11 LLM Provider (OpenRouter)** [67](#llm-provider-openrouter)](#llm-provider-openrouter)

[5. Glossary [67](#glossary)](#glossary)

**  **

# **Introduction**

## **1.1 Purpose**

เอกสารฉบับนี้จัดทำขึ้นเพื่ออธิบายรายละเอียดเชิงฟังก์ชันของส่วนงาน AI ในระบบ B2B Platform Phase 2.1 (AI Chatbot และ Churn Analysis) สำหรับใช้เป็นเอกสารอ้างอิงในการออกแบบ พัฒนา ทดสอบ และตรวจรับระบบ โดยอ้างอิงขอบเขตและความต้องการทางธุรกิจจากเอกสาร BRD และรายการเปลี่ยนแปลงใน MOM

## **1.2 Scope**

ขอบเขตของเอกสารนี้ครอบคลุมเฉพาะส่วนงาน AI ได้แก่ หน้า AI Chatbot (customer-facing และ back office) และหน้า Churn Analysis รวมถึงพฤติกรรมของระบบ หน้าจอการทำงาน กฎทางธุรกิจ การตรวจสอบข้อมูล สิทธิ์การใช้งาน และฟังก์ชัน AI ที่ใช้ร่วมกัน โดยงาน core B2B commerce (Product Catalog, Cart, Quotation, Order, Back Office คลังสินค้า ฯลฯ) อยู่นอกขอบเขตของเอกสารฉบับนี้

## **1.3 Objective Mapping**

| **BRD Objective**         | **Functional Module**                      |
|---------------------------|--------------------------------------------|
| OBJ-014 AI Chatbot        | 2.1 \[Chatbot\] Customer Chat              |
|                           | 2.2 \[Chatbot\] Dashboard                  |
|                           | 2.3 \[Chatbot\] Live Conversations (Admin) |
|                           | 2.4 \[Chatbot\] Chat Log                   |
|                           | 2.5 \[Chatbot\] Knowledge Base             |
|                           | 2.6 \[Chatbot\] Skills                     |
|                           | 2.7 \[Chatbot\] Guardrails                 |
|                           | 2.8 \[Chatbot\] AI Chat Settings           |
|                           | 2.9 \[Chatbot\] Responsibility Management  |
|                           | 2.10 \[Chatbot\] SLA Report                |
| OBJ-013 AI Churn Analysis | 3.1 \[Churn\] Dashboard                    |
|                           | 3.2 \[Churn\] Churn Action                 |
|                           | 3.3 \[Churn\] Churn Settings (Churn Board) |

# **AI Chatbot Functional Specification**

## **2.1 \[Chatbot\] Customer Chat**

### 2.1.1 Overview

หน้าแชทฝั่งลูกค้าเป็น floating widget บนเว็บสำหรับลูกค้าที่ลงชื่อเข้าใช้ (logged-in) เท่านั้น เพื่อสอบถาม-โต้ตอบกับ AI โดยอ้างอิงทั้งฐานความรู้ข้อความ (RAG กรองตามหมวดที่เปิดใช้งาน) และข้อมูลธุรกรรมจริงของลูกค้ารายนั้นผ่าน LangChain tools ผู้ใช้งานหลักคือลูกค้า B2B ที่ล็อกอินเข้าสู่ระบบ การทำงานหลักได้แก่ ส่งข้อความและรับคำตอบแบบ streaming พร้อม citations, ใช้ปุ่มคำถามสำเร็จรูป (FAQ), แนบไฟล์ข้อความ/PDF, ให้คะแนนคำตอบ และรับการส่งต่อไปยังเจ้าหน้าที่ (escalation) เมื่อจำเป็น หลักการสำคัญคือ vector store เก็บคำอธิบาย ส่วนตัวเลขจริงมาจาก real-time API/tool โดย LLM ไม่คำนวณตัวเลขเอง

### 2.1.2 Functional Requirement

| **ID** | **Requirement** |
|----|----|
| FR-CC-001 | ระบบต้องแสดงหน้าต่าง/ปุ่มแชทและอนุญาตให้ใช้งานเฉพาะลูกค้าที่ลงชื่อเข้าใช้ (logged-in) เท่านั้น โดย identity ต้อง derive จากฝั่ง server ตาม auth |
| FR-CC-002 | ระบบต้องให้ผู้ใช้ส่งข้อความได้ด้วยปุ่ม Send หรือปุ่ม Enter พร้อมแสดง typing indicator และรักษาความต่อเนื่องของบทสนทนาด้วย conversationId ที่ server คืนกลับมา |
| FR-CC-003 | ระบบต้องแสดงคำตอบของบอทแบบ streaming ทีละ token ผ่าน SSE/WebSocket |
| FR-CC-004 | ระบบต้องตอบคำถามโดยอ้างอิงจาก Knowledge Base ข้อความ (กรองเฉพาะหมวดที่เปิดใช้งาน) และข้อมูลธุรกรรมของลูกค้า (Products / Quotations / Sales Orders / Invoices และ real-time API) ผ่าน LangChain tools |
| FR-CC-005 | ระบบต้องแสดง citations ("Source n" พร้อม score) เมื่อคำตอบอ้างอิงจาก Knowledge Base หรือข้อมูลธุรกรรม โดยผนวกเมื่อ stream จบ |
| FR-CC-006 | ระบบต้องแสดงปุ่มคำถามสำเร็จรูป (FAQ / Quick Prompts) เฉพาะตอนเริ่มบทสนทนา และเมื่อกดต้องแสดง predefined answer ทันทีถ้ามี มิฉะนั้นให้ส่งเป็นคำถามให้บอทตอบ |
| FR-CC-007 | ระบบต้องอนุญาตให้ลูกค้าแนบเฉพาะไฟล์ข้อความและ PDF ที่อ่าน text ได้ และเมื่อไฟล์เป็นลายมือ/สแกน/ประเภทอื่นต้อง auto-escalate ให้เจ้าหน้าที่ |
| FR-CC-008 | ระบบต้องตอบคำถามปริมาณสินค้าคงคลังเป็นเพียง "มี / ไม่มี" เท่านั้น โดยบังคับผ่าน LangChain stock tool ที่คืนค่า boolean (true/false) และห้ามเปิดเผยจำนวน |
| FR-CC-009 | ระบบต้องแสดง escalation banner แจ้ง "กำลังเชื่อมต่อเจ้าหน้าที่" เมื่อสถานะเป็น ESCALATED และนำบทสนทนาเข้าสู่ pool ให้ผู้ดูแลของลูกค้ารายนั้น (CS/Sales/Sales Manager) claim |
| FR-CC-010 | ระบบต้องให้ลูกค้ากด Like/Dislike เพื่อให้คะแนน (+1/-1) ต่อคำตอบของบอทได้ และบันทึกลงคอลัมน์ rating บนตาราง messages โดยกดซ้ำเป็นการอัปเดตค่า |
| FR-CC-011 | ระบบต้องแสดงข้อความต้อนรับ (greetingMessage จาก Settings) และมาสคอต "Cabley Act1" พร้อม branding เมื่อเปิดแชท |
| FR-CC-012 | ระบบต้องแสดงข้อความทั้งฝั่งลูกค้าและฝั่งผู้ช่วยเพียง 2 ฝั่งเท่านั้น โดยไม่เปิดเผยสถานะดิบ (BOT/ESCALATED/HUMAN) ว่าเป็นบอทหรือเจ้าหน้าที่ให้ลูกค้าเห็น |

### 2.1.3 Business Rules

| **ID** | **Rule** |
|----|----|
| BR-CC-001 | การเข้าถึงแชทจำกัดเฉพาะลูกค้าที่ลงชื่อเข้าใช้ และคำตอบเชิงธุรกรรมต้อง scope เฉพาะข้อมูลของลูกค้ารายนั้น (ผูกกับ session/auth ฝั่ง server) |
| BR-CC-002 | LLM ต้องไม่คำนวณตัวเลขเอง ตัวเลขจริงทั้งหมด (เช่น สถานะออเดอร์, วงเงินคงเหลือ, ราคา, วันจัดส่ง, สต็อก) ต้องมาจาก real-time API/tool เท่านั้น |
| BR-CC-003 | คำถามปริมาณสินค้าคงคลังตอบได้เพียง "มี / ไม่มี" ห้ามเปิดเผยจำนวน โดย stock tool คืนค่า boolean เท่านั้น |
| BR-CC-004 | หัวข้อ out-of-scope ได้แก่ การต่อรองราคา, การร้องเรียน และการขอเพิ่มวงเงิน ต้อง escalate ให้เจ้าหน้าที่ |
| BR-CC-005 | ไฟล์แนบรองรับเฉพาะข้อความและ PDF ที่อ่าน text ได้ ไฟล์ลายมือ/สแกน/ประเภทอื่นต้อง auto-escalate ให้เจ้าหน้าที่โดยอัตโนมัติ |
| BR-CC-006 | ปุ่ม FAQ / Quick Prompts เป็นแบบ predefined เท่านั้น แสดงเฉพาะตอนเริ่มบทสนทนา ไม่มี proactive card และไม่มี follow-up chip |
| BR-CC-007 | ต้องไม่เปิดเผยให้ลูกค้าทราบว่ากำลังคุยกับบอทหรือเจ้าหน้าที่ คำตอบของเจ้าหน้าที่ต้องแสดงหน้าตาเหมือน assistant |
| BR-CC-008 | Rating บันทึกเป็น 1 คอลัมน์ (rating) บนตาราง messages และผูกกับ message id จริง โดยกดได้เฉพาะข้อความของบอทเท่านั้น |
| BR-CC-009 | เป้าหมาย SLA (first-response / resolve) และการตั้งค่า LLM provider/model เป็นค่าที่ configurable ผ่าน Settings โดย provider เริ่มต้นเป็น OpenRouter |

### 2.1.4 Screen Specification

(รูปที่ n หน้าแชทฝั่งลูกค้า)

<img src="./.claude/skills/meowskills-docx/output/.media/media/image1.png" style="width:5.90551in;height:7.0333in" />

ตารางรายละเอียดของหน้าจอ

| **Field** | **Type** | **Required** | **Editable** | **Default** | **Description** |
|----|----|----|----|----|----|
| Chat Launcher (FAB) |  |  |  |  |  |
| Chat FAB | IconButton | Y | N | \- | ปุ่มแชทลอยมุมขวาล่าง แสดงเฉพาะเมื่อ session เป็น logged-in |
| Unread badge | Badge | N | N | \- | ตัวเลขข้อความที่ยังไม่ได้อ่านจากเจ้าหน้าที่บน FAB (ซ่อนเมื่อเป็น 0) |
| Header |  |  |  |  |  |
| Mascot "Cabley Act1" | Avatar/Image | Y | N | \- | มาสคอต BCC แสดงที่มุมซ้ายของหัวหน้าต่าง |
| Title | Label | Y | N | \- | ชื่อหัวหน้าต่างแชท เช่น "BCC AI Assistant" (จาก Settings) |
| Minimize / Close | IconButton | Y | N | \- | ปุ่มย่อ/ปิดหน้าต่างแชท |
| Message List |  |  |  |  |  |
| Greeting message | Markdown | Y | N | Thai | ข้อความต้อนรับ เป็นฟองแรกจากบอทเมื่อเปิดแชท |
| Sender side | enum(me / support) | Y | N | \- | ฝั่งของข้อความ: ลูกค้าเป็น "me", assistant/staff/system เป็น "support" (แสดง 2 ฝั่งเท่านั้น) |
| Content | Markdown | Y | N | \- | เนื้อหาข้อความ แสดงแบบ streaming ทีละ token ระหว่างบอทตอบ |
| Timestamp | DateTime | N | N | \- | เวลาของข้อความ แสดงขนาดเล็กใต้ฟอง |
| Streaming indicator | ProgressBar/dots | N | N | \- | สัญลักษณ์ "…"/typing ระหว่างที่ stream ยังไม่จบ |
| Source chip | Citation | N | N | \- | ป้ายอ้างอิง "Source n" พร้อม score (0–1) แสดงเมื่อ stream จบ ลูกค้าคลิกไม่ได้ |
| Like / Dislike | IconButton(toggle) | N | Y | \- | ปุ่มให้คะแนน +1/-1 ต่อข้อความบอทเท่านั้น กดซ้ำเป็นการอัปเดต ไฮไลต์ค่าที่เลือกล่าสุด |
| Escalation notice | Label(banner) | N | N | \- | แถบแจ้ง "กำลังเชื่อมต่อเจ้าหน้าที่" (สีเหลืองอำพัน) แสดงเมื่อสถานะเป็น ESCALATED |
| Quick Prompts (FAQ) |  |  |  |  |  |
| Starter chip | Chip | N | N | \- | ปุ่มคำถามสำเร็จรูป แสดงเมื่อบทสนทนายังว่าง กดแล้วส่ง label หรือแสดง predefined answer ทันที (ถ้ามี) |
| Composer |  |  |  |  |  |
| Message input | Textbox | Y | Y | \- | ช่องพิมพ์ข้อความ ต้องไม่ว่างก่อนส่ง กด Enter เพื่อส่ง รองรับ multiline |
| Send | Button/IconButton | Y | N | \- | ปุ่มส่งข้อความ disabled เมื่อช่องว่างหรือกำลัง stream |
| Attach file | FileUpload | N | Y | \- | ปุ่มแนบไฟล์ รับเฉพาะ text และ text-embedded PDF ไฟล์อื่น/ลายมือ auto-escalate |
| Attached file chip | Chip | N | Y | \- | แสดงชื่อไฟล์ที่แนบพร้อมปุ่มลบ (ลบได้ก่อนส่ง) |
| Unsupported-file notice | Label | N | N | \- | ข้อความแจ้งเมื่อไฟล์ไม่รองรับ ว่าจะส่งต่อให้เจ้าหน้าที่ |

### 2.1.5 Validation Rules

| **Field** | **Validation** | **Error Message** |
|----|----|----|
| Message input | ต้องไม่เป็นค่าว่างก่อนส่ง | "กรุณาพิมพ์ข้อความก่อนส่ง" |
| Attach file | รับเฉพาะไฟล์ข้อความและ PDF ที่อ่าน text ได้ | "ไฟล์นี้ไม่รองรับ ระบบจะส่งต่อให้เจ้าหน้าที่ดูแลแทน" |
| Chat FAB / Access | ต้องเป็นลูกค้าที่ลงชื่อเข้าใช้ (logged-in) | "กรุณาเข้าสู่ระบบเพื่อใช้งานแชท" |

### 2.1.6 Exception Handling

| **Scenario** | **System Response** |
|----|----|
| LLM/model provider ไม่พร้อมใช้งานหรือ timeout | แสดงข้อความแจ้งข้อผิดพลาดเป็นมิตรและให้ผู้ใช้ลองใหม่ หรือ escalate ให้เจ้าหน้าที่ |
| คำตอบมีความมั่นใจต่ำ (low-confidence) หรือไม่พบข้อมูลใน Knowledge Base | แจ้งว่าไม่พบข้อมูลที่แน่ชัด และเสนอส่งต่อให้เจ้าหน้าที่ |
| LangChain tool / real-time API เรียกไม่สำเร็จ | ไม่เดาตัวเลข แจ้งว่าไม่สามารถดึงข้อมูลได้ในขณะนี้และให้ลองใหม่หรือ escalate |
| ลูกค้าแนบไฟล์ที่ไม่รองรับ (ลายมือ/สแกน/ไฟล์อื่น) | แสดง Unsupported-file notice และ auto-escalate ให้เจ้าหน้าที่ |
| หัวข้อ out-of-scope (ต่อรองราคา/ร้องเรียน/ขอเพิ่มวงเงิน) | escalate ให้เจ้าหน้าที่ พร้อมแสดง escalation banner |
| Guardrail block (คำถามละเมิดนโยบาย หรือคำถามจำนวนสต็อก) | ปฏิเสธการเปิดเผยข้อมูลต้องห้าม เช่น ตอบสต็อกเป็น "มี/ไม่มี" เท่านั้น โดยไม่บอกจำนวน |
| การเชื่อมต่อ streaming (SSE/WebSocket) หลุด | หยุด streaming indicator และแจ้งให้ผู้ใช้ส่งข้อความใหม่อีกครั้ง |

## 2.2 \[**Chatbot\] Dashboard**

### 2.2.1 Overview

หน้า Dashboard เป็นหน้า Landing/Overview ของฝั่ง back office ที่สรุปสถานะการทำงานของแชทบอทในภาพรวม เพื่อให้เจ้าหน้าที่และหัวหน้าเห็นภาพว่า "วันนี้ต้องดูอะไร" ก่อนลงรายละเอียดในหน้าอื่น หน้านี้เป็นหน้ารวมตัวเลขแบบ read-only ทั้งหมด ไม่ใช่หน้าจัดการข้อมูล โดยดึงค่ามาแบบ roll-up จากข้อมูลของ Live Conversations (LC), SLA Report (SR), Feedback (HITL) และ Knowledge Base (KB) ทุก tile ที่ actionable ทำได้เพียงการ drill-down ไปยังหน้าปลายทางที่เกี่ยวข้อง หน้านี้ไม่มี global period filter โดยแต่ละ tile จะระบุขอบเขตเวลาของตัวเอง (snapshot ปัจจุบัน หรือ rolling window คงที่)

### 2.2.2 Functional Requirement

| **ID** | **Requirement** |
|----|----|
| FR-DB-001 | ระบบต้องแสดง Escalation KPIs เป็น stat tile สามค่า ได้แก่ จำนวนที่รอ claim ใน pool, จำนวนที่กำลังดูแล (on-hand) ของผู้ใช้ปัจจุบัน และจำนวนที่ปิดวันนี้ (resolved today) |
| FR-DB-002 | ระบบต้องรองรับการคลิกที่ Escalation KPI แต่ละ tile เพื่อ drill-down ไปยังหน้า Live Conversations (LC) พร้อม filter ที่สอดคล้อง (pool / mine / resolved-today) |
| FR-DB-003 | ระบบต้องแสดง SLA Snapshot สรุปค่าเฉลี่ย first-response และ resolve duration รวมถึง % over SLA target ตาม rolling window คงที่ (measured only ไม่ enforce) |
| FR-DB-004 | ระบบต้องรองรับการคลิกที่บล็อก SLA Snapshot เพื่อ drill-down ไปยังหน้า SLA Report (SR) |
| FR-DB-005 | ระบบต้องแสดง Feedback Ratio เป็น donut chart สัดส่วน Like/Dislike ต่อคำตอบบอท พร้อมแนวโน้ม (sparkline) และจำนวนคำตอบที่ให้คะแนน โดยดึงจาก messages.rating |
| FR-DB-006 | ระบบต้องแสดง Conversation Volume ตามช่วงเวลาแบบ chart โดยแยกซีรีส์ bot vs human และแสดงจำนวนรวมบทสนทนา |
| FR-DB-007 | ระบบต้องแสดง Knowledge Health เป็น stat tile ตามสถานะเอกสาร (ready / out_of_sync / failed) พร้อมจำนวนเอกสารทั้งหมด |
| FR-DB-008 | ระบบต้องรองรับการคลิกที่ Knowledge Health tile เพื่อ drill-down ไปยังหน้า Knowledge Base (KB) พร้อม filter ตามสถานะ |
| FR-DB-009 | ระบบต้องแสดง Toolbar ระบุเวลา "ข้อมูล ณ HH:mm" พร้อมปุ่มรีเฟรช และป้ายกำกับ rolling window ของ aggregate tiles |
| FR-DB-010 | ระบบต้องแสดงข้อมูลทุกค่าเป็น read-only roll-up โดยไม่มีการสร้างหรือแก้ไข object ใด ๆ บนหน้านี้ |

### 2.2.3 Business Rules

| **ID** | **Rule** |
|----|----|
| BR-DB-001 | หน้านี้เป็น overview เชิงสรุปเท่านั้น ไม่มี objective ใหม่ ทุก field เป็น read-only roll-up จาก LC / SR / Feedback / KB และ action ที่ทำได้คือ drill-down เท่านั้น |
| BR-DB-002 | หน้านี้ไม่มี global period filter เนื่องจาก tile ผสมสองแบบ คือ snapshot ปัจจุบัน (pending / on-hand / resolved-today, KB health) และ rolling aggregate (SLA / feedback / volume) |
| BR-DB-003 | Snapshot tiles ใช้ขอบเขตเวลา "ตอนนี้/วันนี้"; aggregate tiles ใช้ rolling window คงที่ (default 7 วัน) โดยแต่ละ tile ระบุขอบเขตเวลาของตัวเอง |
| BR-DB-004 | On-hand นับเฉพาะ conversation ที่ control_status=HUMAN และ claimed_by_staff_id เป็นผู้ใช้ปัจจุบันเท่านั้น |
| BR-DB-005 | Resolved today ผูกกับ "วันนี้" ตายตัว (resolved_at = วันนี้) ไม่ผันแปรตาม period |
| BR-DB-006 | Feedback Ratio นับเฉพาะ message ที่มี rating ไม่เท่ากับ null (+1 / -1) ภายใน rolling window |
| BR-DB-007 | % over SLA target คำนวณได้ต่อเมื่อมีการตั้ง SLA target ไว้ (Settings CS-4) และเป็นค่า measure-only ไม่มีการบังคับ |
| BR-DB-008 | ค่า stat tile ที่เป็น 0 ให้แสดงเลข 0 ไม่ซ่อน tile |
| BR-DB-009 | ขอบเขต metric ที่แสดงจริงและค่า rolling window เริ่มต้น ยังต้องยืนยันกับ business (open item) |

### 2.2.4 Screen Specification

(รูปที่ n หน้าแดชบอร์ดแชทบอท)

<img src="./.claude/skills/meowskills-docx/output/.media/media/image2.png" style="width:5.90551in;height:4.10105in" />

ตารางรายละเอียดของหน้าจอ

<table>
<colgroup>
<col style="width: 15%" />
<col style="width: 16%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 18%" />
<col style="width: 23%" />
</colgroup>
<thead>
<tr>
<th><strong>Field</strong></th>
<th><strong>Type</strong></th>
<th><strong>Required</strong></th>
<th><strong>Editable</strong></th>
<th><strong>Default</strong></th>
<th><strong>Description</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>Toolbar</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>As-of / Refresh</td>
<td>Label + IconButton</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>แสดง "ข้อมูล ณ HH:mm" ตาม server clock พร้อมปุ่มรีเฟรช</td>
</tr>
<tr>
<td>Rolling window label</td>
<td>Label</td>
<td>N</td>
<td>N</td>
<td>7 days</td>
<td>ป้ายกำกับหน้าต่างเวลาของ aggregate tiles เช่น "เฉลี่ย 7 วันล่าสุด"</td>
</tr>
<tr>
<td>Escalation KPIs (DB-1)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Pending in pool</td>
<td>Number (stat tile)</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>• นับ conversation ที่ control_status=ESCALATED (ยังไม่ claim); snapshot ปัจจุบัน; label "รอ claim ใน pool"; drill<br />
• LC (filter=pool)</td>
</tr>
<tr>
<td>On-hand</td>
<td>Number (stat tile)</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>• นับ conversation ที่ control_status=HUMAN และ claimed_by_staff_id = ผู้ใช้ปัจจุบัน; label "กำลังดูแล (on-hand)"; drill<br />
• LC (filter=mine/claimed)</td>
</tr>
<tr>
<td>Resolved today</td>
<td>Number (stat tile)</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>• นับ conversation ที่ปิดโดย resolved_at = วันนี้; label "ปิดวันนี้"; drill<br />
• LC (filter=resolved,today)</td>
</tr>
<tr>
<td>SLA Snapshot (DB-2)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Avg first-response</td>
<td>Number/Duration (stat tile)</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>• ค่าเฉลี่ย first-response duration ตาม rolling window; ถ้าไม่มีข้อมูลแสดง "–"; drill<br />
• SR</td>
</tr>
<tr>
<td>Avg resolve</td>
<td>Number/Duration (stat tile)</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>• ค่าเฉลี่ย resolve duration ตาม rolling window; ถ้าไม่มีข้อมูลแสดง "–"; drill<br />
• SR</td>
</tr>
<tr>
<td>% over SLA target</td>
<td>Number/% (stat tile)</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>• เปรียบเทียบ duration กับ SLA target (Settings CS-4); measure-only; drill<br />
• SR</td>
</tr>
<tr>
<td>SLA window label</td>
<td>Label</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>ป้ายกำกับ rolling window เช่น "เฉลี่ย 7 วันล่าสุด"</td>
</tr>
<tr>
<td>Feedback Ratio (DB-3)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Like / Dislike ratio</td>
<td>Chart (donut)</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>สัดส่วน Like vs Dislike จาก messages.rating (+1 / -1, non-null) ตาม rolling window พร้อม %</td>
</tr>
<tr>
<td>Rating trend</td>
<td>Chart/Sparkline</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>เส้นแนวโน้มสัดส่วน Like จาก messages.rating จัดกลุ่มตามวัน</td>
</tr>
<tr>
<td>Rated count</td>
<td>Number</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>จำนวนคำตอบที่ให้คะแนน (rating ไม่เท่ากับ null) แสดงใต้ chart</td>
</tr>
<tr>
<td>Conversation Volume (DB-4)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Volume over time</td>
<td>Chart (bar/line)</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>จำนวนบทสนทนา/ข้อความจัดกลุ่มตามวันบน rolling window; แกน X = เวลา, Y = จำนวน</td>
</tr>
<tr>
<td>Bot vs human split</td>
<td>Chart (stacked/series)</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>สองซีรีส์/สแต็ก bot vs human จาก control_status (BOT vs ESCALATED/HUMAN)</td>
</tr>
<tr>
<td>Total conversations</td>
<td>Number</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>จำนวนรวมบทสนทนาตาม rolling window แสดงมุม chart</td>
</tr>
<tr>
<td>Knowledge Health (DB-5)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Ready count</td>
<td>Number (stat tile)</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>• นับเอกสารที่ status=ready; badge เขียว; snapshot ปัจจุบัน; drill<br />
• KB (filter=ready)</td>
</tr>
<tr>
<td>Out-of-sync count</td>
<td>Number (stat tile)</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>• นับเอกสารที่ status=out_of_sync; badge amber; เน้นเมื่อ มากกว่า 0; drill<br />
• KB (filter=out_of_sync)</td>
</tr>
<tr>
<td>Failed count</td>
<td>Number (stat tile)</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>• นับเอกสารที่ status=failed; badge แดง; เน้นเมื่อ มากกว่า 0; drill<br />
• KB (filter=failed)</td>
</tr>
<tr>
<td>Total documents</td>
<td>Number</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>จำนวนเอกสารทั้งหมดแสดงเป็นบริบท</td>
</tr>
</tbody>
</table>

### 2.2.5 Validation Rules

| **Field** | **Validation** | **Error Message** |
|----|----|----|
| Avg first-response / Avg resolve | ถ้าไม่มีข้อมูลในช่วง rolling window ให้แสดง "–" | ไม่มีข้อมูล SLA ในช่วงเวลาที่กำหนด |
| % over SLA target | ต้องมีการตั้ง SLA target (Settings CS-4) จึงจะคำนวณได้ | ยังไม่ได้ตั้งค่าเป้าหมาย SLA |
| Like / Dislike ratio, Rated count | นับเฉพาะ message ที่ rating ไม่เท่ากับ null | ยังไม่มีการให้คะแนนคำตอบในช่วงเวลานี้ |

### 2.2.6 Exception Handling

| **Scenario** | **System Response** |
|----|----|
| ไม่มีข้อมูล SLA / feedback / volume ในช่วง rolling window | แสดง "–" หรือ empty state ของ chart แทนตัวเลข โดยไม่ทำให้หน้าจอ error |
| Stat tile มีค่าเป็น 0 | แสดงเลข 0 ไม่ซ่อน tile |
| ยังไม่ได้ตั้ง SLA target | ซ่อนหรือแสดง "–" ที่ tile % over SLA target พร้อมข้อความว่ายังไม่ได้ตั้งเป้าหมาย |
| ดึงข้อมูล roll-up จากแหล่ง (LC/SR/Feedback/KB) ไม่สำเร็จ | แสดงสถานะโหลดล้มเหลวเฉพาะ tile นั้น พร้อมปุ่มให้รีเฟรชใหม่ โดยไม่กระทบ tile อื่น |
| ผู้ใช้กด drill-down แต่ปลายทางไม่มีสิทธิ์เข้าถึง | ระบบไม่ทำการ navigate และแจ้งเตือนว่าไม่มีสิทธิ์เข้าถึงหน้าปลายทาง |
| ข้อมูล ณ เวลาล้าสมัย | แสดง timestamp "ข้อมูล ณ HH:mm" ให้ผู้ใช้กดปุ่มรีเฟรชเพื่อดึงข้อมูลล่าสุด |

## **2.3 \[Chatbot\] Live Conversations (Admin)**

### 2.3.1 Overview

หน้า Live Conversations เป็นหน้า Back Office สำหรับเจ้าหน้าที่ (Admin/Staff) ใช้จัดการบทสนทนาที่ถูก escalate ออกจากบอทมาให้คนตอบ โดยแสดงคิวบทสนทนาที่จัดกลุ่มตามลูกค้า/บริษัท และเรียงลำดับแบบ "Escalated & On-hand First" เจ้าหน้าที่เห็นเฉพาะลูกค้าที่ตนมีสิทธิ์ตาม Responsibility Management (RM) สามารถ claim บทสนทนาที่อยู่ในสถานะ ESCALATED มาตอบแทนบอท และปิดเคสเพื่อคืนการดูแลกลับไปยังบอท ระบบยังบันทึกค่าเวลาสำคัญ (escalated_at, first_response_at, resolved_at) โดยอัตโนมัติเพื่อป้อนให้รายงาน SLA (SR) Control Status ของบทสนทนามี 3 สถานะคือ BOT, ESCALATED และ HUMAN (on-hand)

### 2.3.2 Functional Requirement

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th><strong>ID</strong></th>
<th><strong>Requirement</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>FR-LC-001</td>
<td>ระบบต้องแสดงคิวบทสนทนาเป็นรายการลูกค้า/บริษัท (แถวละ 1 ราย) พร้อม badge สถานะ, จำนวนแชท และตัวอย่างข้อความล่าสุด</td>
</tr>
<tr>
<td>FR-LC-002</td>
<td>ระบบต้องรองรับการค้นหาบทสนทนาด้วย customerId/companyId หรือชื่อบริษัท แบบค้นหาบางส่วน (partial match) พร้อม debounce</td>
</tr>
<tr>
<td>FR-LC-003</td>
<td>ระบบต้องมี toggle "Escalated &amp; On-hand First" ที่เมื่อเปิด (ค่าเริ่มต้น) จะจัดกลุ่มบทสนทนา PENDING (ESCALATED + HUMAN) ไว้บนสุดก่อนกลุ่ม BOT โดยไม่กรองสถานะใดออก</td>
</tr>
<tr>
<td>FR-LC-004</td>
<td>ระบบต้องรวม escalated chat (สถานะ ESCALATED ที่ยังไม่ claim) ไว้ใน escalation pool กลาง และแยกมุมมอง "escalated" (รอ claim) ออกจาก "on-hand" (HUMAN)</td>
</tr>
<tr>
<td>FR-LC-005</td>
<td>ระบบต้องแสดงในคิวเฉพาะลูกค้าที่ผู้ใช้มีสิทธิ์เห็นตาม RM (ผู้ดูแลโดยตรง ∪ manager roll-up ทุกชั้น) ลูกค้าที่ไม่มีสิทธิ์ต้องไม่ปรากฏในลิสต์</td>
</tr>
<tr>
<td>FR-LC-006</td>
<td>• ระบบต้องให้ผู้ใช้ claim บทสนทนาที่ตนเห็นและอยู่ในสถานะ ESCALATED ได้ โดยการ claim ต้องเปลี่ยนสถานะ ESCALATED<br />
• HUMAN และผูก claimed_by_staff_id ของผู้ claim</td>
</tr>
<tr>
<td>FR-LC-007</td>
<td>ระบบต้องแสดง Thread pane ที่รวมทุก thread ของลูกค้าที่เลือก เรียงจากเก่าไปใหม่ต่อเนื่อง และแยกฟองข้อความตามผู้ส่ง (customer/staff/system) พร้อม auto-scroll ไปข้อความล่าสุด</td>
</tr>
<tr>
<td>FR-LC-008</td>
<td>ระบบต้องให้ผู้ใช้ตอบข้อความ (Reply) ได้เฉพาะบทสนทนาสถานะ HUMAN ที่ตน claim โดยบันทึกข้อความเป็น sender = staff และผูก staffId ผู้ตอบ</td>
</tr>
<tr>
<td>FR-LC-009</td>
<td>ระบบต้องแสดงว่าใครเป็นผู้ตอบ (Replied-by attribution) บนฟองข้อความของเจ้าหน้าที่ทุกข้อความ</td>
</tr>
<tr>
<td>FR-LC-010</td>
<td>• ระบบต้องมีปุ่ม Resolve &amp; Return to Bot ที่เปลี่ยนสถานะ HUMAN<br />
• BOT เพื่อคืนการดูแลกลับไปยังบอท</td>
</tr>
<tr>
<td>FR-LC-011</td>
<td>ระบบต้องให้ผู้ใช้เพิ่ม/ลบ tag chips และบันทึก notes อิสระต่อบทสนทนาได้</td>
</tr>
<tr>
<td>FR-LC-012</td>
<td>ระบบต้องบันทึกค่าเวลา escalated_at, first_response_at และ resolved_at โดยอัตโนมัติ เพื่อป้อนให้ SLA Report (SR)</td>
</tr>
</tbody>
</table>

### 2.3.3 Business Rules

| **ID** | **Rule** |
|----|----|
| BR-LC-001 | Control Status ไหลตามลำดับ: ESCALATED --Claim--\> HUMAN --Resolve--\> BOT เท่านั้น |
| BR-LC-002 | Visibility ของคิวถูกกำหนดโดย RM (customer_assignment ∪ staff_hierarchy roll-up ทุกชั้น) — ผู้ใช้เห็นเฉพาะลูกค้าที่ตนดูแลโดยตรงหรือครอบคลุมในสายบังคับบัญชา |
| BR-LC-003 | การ Claim ไม่ถูกจำกัดเพิ่มโดย RM — หากผู้ใช้เห็นบทสนทนาและสถานะเป็น ESCALATED ก็สามารถ claim ได้ |
| BR-LC-004 | Claim button เปิดใช้งานได้เฉพาะเมื่อสถานะเป็น ESCALATED เท่านั้น |
| BR-LC-005 | Reply เปิดใช้งานได้เฉพาะบทสนทนาสถานะ HUMAN ที่ผู้ใช้เป็นผู้ claim; เมื่อสถานะเป็น BOT หรือ ESCALATED ต้อง disabled |
| BR-LC-006 | Resolve & Return to Bot เปิดใช้งานได้เฉพาะสถานะ HUMAN |
| BR-LC-007 | escalated_at เป็นจุดเริ่มนับ SLA ทั้งสองค่า (first-response และ resolve); first_response_at บันทึกเมื่อ staff ส่ง Reply แรกหลัง ESCALATED |
| BR-LC-008 | ค่า escalated_at, first_response_at, resolved_at เป็นค่า system บน conversations ไม่ใช่ฟิลด์ที่ผู้ใช้กรอก |
| BR-LC-009 | ค่า SLA เวลาตอบหลัง escalate ยังต้องยืนยัน (CHG-M02); Back Office ยังทำงานบน demo-store และยังไม่ผูก API จริง (CHG-C01) |

### 2.3.4 Screen Specification

(รูปที่ n หน้าจัดการบทสนทนาสด)

<img src="./.claude/skills/meowskills-docx/output/.media/media/image3.png" style="width:5.90551in;height:4.10105in" />

ตารางรายละเอียดของหน้าจอ

<table>
<colgroup>
<col style="width: 16%" />
<col style="width: 23%" />
<col style="width: 10%" />
<col style="width: 11%" />
<col style="width: 19%" />
<col style="width: 18%" />
</colgroup>
<thead>
<tr>
<th><strong>Field</strong></th>
<th><strong>Type</strong></th>
<th><strong>Required</strong></th>
<th><strong>Editable</strong></th>
<th><strong>Default</strong></th>
<th><strong>Description</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>Header / Toolbar (LC-1)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Title</td>
<td>Label</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>หัวข้อรายการ แสดงคำว่า "Customers"</td>
</tr>
<tr>
<td>Search customer/company</td>
<td>Textbox</td>
<td>N</td>
<td>Y</td>
<td>-</td>
<td>ช่องค้นหาลูกค้า/บริษัทด้วย company id หรือชื่อ (และชื่อลูกค้าถ้ามี) แบบบางส่วน มี debounce</td>
</tr>
<tr>
<td>Sort toggle (LC-2)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>"Escalated &amp; On-hand First"</td>
<td>Toggle</td>
<td>Y</td>
<td>Y</td>
<td>-</td>
<td>สลับการจัดลำดับทั้งลิสต์ เปิด = จัดกลุ่ม Pending (ESCALATED + HUMAN) ไว้บนสุดก่อนกลุ่ม BOT; ปิด = เรียงปกติ (ไม่กรองสถานะออก)</td>
</tr>
<tr>
<td>Section groups (เมื่อ toggle เปิด)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>"PENDING — ESCALATED &amp; ON-HAND"</td>
<td>Section header</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>หัวข้อกลุ่มบทสนทนาที่ control_status ∈ {ESCALATED, HUMAN}; หากว่างแสดง "No tasks left"</td>
</tr>
<tr>
<td>"BOT"</td>
<td>Section header</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>หัวข้อกลุ่มบทสนทนาที่ control_status = BOT (บอทดูแลอยู่)</td>
</tr>
<tr>
<td>Queue Row (LC-1 / LC-2)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Company</td>
<td>Label</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>ชื่อบริษัท + รหัส ในฟิลด์เดียว (บรรทัดหลัก); เรียง/กรองได้</td>
</tr>
<tr>
<td>Status badge</td>
<td>Badge</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>Bot (grey/blue) / Escalated (amber) / Human (on-hand, blue) มุมขวาแถว</td>
</tr>
<tr>
<td>Chat count</td>
<td>Badge</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>จำนวนแชทของลูกค้า แสดงเป็น "n chats"</td>
</tr>
<tr>
<td>Last message preview</td>
<td>Label (truncated)</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>ตัวอย่างข้อความล่าสุดตัดบรรทัดเดียว ใต้ชื่อบริษัท</td>
</tr>
<tr>
<td>Thread Pane — Message bubble (LC-4)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Sender</td>
<td>enum(customer/staff/system)</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>จัดฝั่ง/สีตามผู้ส่ง (customer ซ้าย, staff ขวา, system กลาง)</td>
</tr>
<tr>
<td>Content</td>
<td>Markdown</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>เนื้อหาข้อความในฟอง</td>
</tr>
<tr>
<td>Timestamp</td>
<td>DateTime</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>เวลาข้อความ แสดงตัวเล็กใต้ฟอง</td>
</tr>
<tr>
<td>Ordering</td>
<td>–</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>• เรียงข้อความเก่า<br />
• ใหม่ต่อเนื่องทุก thread พร้อม auto-scroll ไปข้อความล่าสุด</td>
</tr>
<tr>
<td>Replied-by attribution</td>
<td>Label</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>ชื่อเจ้าหน้าที่ผู้ตอบบนฟอง staff (ต้องแสดงว่าใครเป็นผู้ตอบ)</td>
</tr>
<tr>
<td>System event note</td>
<td>Label (system)</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>ฟองกลางสีอ่อน แจ้งเหตุการณ์ระบบ เช่น escalate/claim/resolve</td>
</tr>
<tr>
<td>Claim (LC-3)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Claim button</td>
<td>Button</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>• เปิดใช้งานเมื่อสถานะ ESCALATED (ไม่เช็ค RM เพิ่ม); กด<br />
• เปลี่ยน ESCALATED<br />
• HUMAN และผูก claimed_by_staff_id</td>
</tr>
<tr>
<td>Reply composer (LC-5)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Reply input</td>
<td>Textarea</td>
<td>Y</td>
<td>Y</td>
<td>-</td>
<td>ช่องพิมพ์ตอบแบบ multiline; เปิดใช้งานเฉพาะสถานะ HUMAN ที่ตน claim; disabled เมื่อ BOT/ESCALATED</td>
</tr>
<tr>
<td>Send reply</td>
<td>Button</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>ส่งข้อความ บันทึกเป็น message sender = staff และผูก staffId ผู้ตอบ; disabled เมื่อว่างหรือสถานะ ไม่เท่ากับ HUMAN</td>
</tr>
<tr>
<td>Replied-by badge</td>
<td>Label</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>ชื่อผู้ตอบแนบข้อความ สะท้อนใน Thread pane</td>
</tr>
<tr>
<td>Resolve (LC-6)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Resolve &amp; Return to Bot</td>
<td>Button</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>• เปิดใช้งานเฉพาะสถานะ HUMAN; กด<br />
• เปลี่ยน HUMAN<br />
• BOT และบันทึก resolved_at</td>
</tr>
<tr>
<td>Meta — Tags (LC-7)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Tag chips</td>
<td>Chip/Tag</td>
<td>N</td>
<td>Y</td>
<td>-</td>
<td>เพิ่ม/ลบ chip ต่อบทสนทนา (เพิ่มด้วย input + Enter, ลบด้วย ×)</td>
</tr>
<tr>
<td>Meta — Notes (LC-7)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Notes</td>
<td>Textarea</td>
<td>N</td>
<td>Y</td>
<td>-</td>
<td>บันทึกอิสระต่อบทสนทนา; auto-save/บันทึกเมื่อ blur</td>
</tr>
</tbody>
</table>

### 2.3.5 Validation Rules

| **Field** | **Validation** | **Error Message** |
|----|----|----|
| Search customer/company | จับคู่ company id/ชื่อแบบบางส่วน; ใช้ debounce ก่อนค้นหา | "ไม่พบลูกค้าหรือบริษัทที่ค้นหา" |
| Claim button | เปิดใช้งานเฉพาะสถานะ ESCALATED เท่านั้น | "ไม่สามารถ claim ได้ เนื่องจากบทสนทนาไม่อยู่ในสถานะ ESCALATED" |
| Reply input | ต้องไม่เว้นว่าง (non-empty) ก่อนส่ง และสถานะต้องเป็น HUMAN ที่ตน claim | "กรุณาพิมพ์ข้อความก่อนส่ง" |
| Send reply | disabled เมื่อข้อความว่างหรือสถานะ ไม่เท่ากับ HUMAN | "ไม่สามารถส่งข้อความได้ในสถานะปัจจุบัน" |
| Resolve & Return to Bot | เปิดใช้งานเฉพาะสถานะ HUMAN | "ปิดเคสได้เฉพาะบทสนทนาที่อยู่ในสถานะ HUMAN" |
| Tag chips | เพิ่ม/ลบ chip ต่อบทสนทนา ไม่ควรซ้ำ | "แท็กนี้มีอยู่แล้ว" |

### 2.3.6 Exception Handling

| **Scenario** | **System Response** |
|----|----|
| ผู้ใช้กด Claim แต่บทสนทนาถูก claim ไปแล้วโดยเจ้าหน้าที่อื่น (claim conflict) | แสดงข้อความ "บทสนทนานี้ถูก claim โดยเจ้าหน้าที่อื่นแล้ว" ปิดปุ่ม Claim และรีเฟรชสถานะแถวเป็น HUMAN พร้อมชื่อผู้ claim |
| ผู้ใช้กด Claim บทสนทนาที่สถานะเปลี่ยนไปแล้ว (ไม่ใช่ ESCALATED) | ปฏิเสธการ claim และแสดง "ไม่สามารถ claim ได้ เนื่องจากสถานะเปลี่ยนไปแล้ว" พร้อมรีเฟรชคิว |
| ส่ง Reply ล้มเหลว (เครือข่าย/เซิร์ฟเวอร์ผิดพลาด) | คงข้อความในช่องพิมพ์ไว้ ไม่ล้างข้อมูล และแสดง "ส่งข้อความไม่สำเร็จ กรุณาลองใหม่อีกครั้ง" พร้อมปุ่ม Retry |
| Escalation pool ว่าง (ไม่มีบทสนทนา ESCALATED/HUMAN ในมุมมอง) | แสดงสถานะว่าง "No tasks left" / "ไม่มีบทสนทนาในคิว" (แยกข้อความ escalated vs on-hand) |
| ผู้ใช้พยายามเข้าถึงบทสนทนาที่ไม่มีสิทธิ์ตาม RM (visibility/permission denied) | ไม่แสดงบทสนทนานั้นในคิว และหากเข้าถึงโดยตรง แสดง "คุณไม่มีสิทธิ์เข้าถึงบทสนทนานี้" |
| โหลดคิวบทสนทนาล้มเหลว | แสดงแถบ error พร้อมปุ่ม Retry เพื่อโหลดคิวใหม่ |
| กำลังโหลดคิว | แสดง skeleton rows ระหว่างดึงข้อมูล |
| Resolve & Return to Bot ล้มเหลว | คงสถานะ HUMAN ไว้ ไม่บันทึก resolved_at และแสดง "ปิดเคสไม่สำเร็จ กรุณาลองใหม่อีกครั้ง" |

## **2.4 \[Chatbot\] Chat Log**

### 2.4.1 Overview

หน้า Chat Log แสดงประวัติการสนทนาระดับข้อความ (message-level) ของทุกบทสนทนาแบบ read-only เพื่อให้ผู้ใช้งานสามารถตรวจสอบย้อนหลังได้ ระบบแสดงข้อมูลในรูปแบบตารางประกอบด้วย Date/Time, Owner (User/Assistant/Staff), Company, Message และ Rating พร้อมความสามารถในการกรองและค้นหา ผู้ใช้สามารถคลิกแต่ละแถวเพื่อเปิดหน้ารายละเอียดข้อความแบบเต็มได้ ทั้งหน้าเป็น read-only ไม่มีการแก้ไขหรือลบข้อความ

### 2.4.2 Functional Requirement

| **ID** | **Requirement** |
|----|----|
| FR-CL-001 | ระบบต้องแสดงประวัติข้อความในรูปแบบตาราง ประกอบด้วยคอลัมน์ Date/Time, Owner, Company, Message และ Rating โดยเรียงลำดับจากใหม่ไปเก่า |
| FR-CL-002 | ระบบต้องแสดง Owner ของแต่ละข้อความเป็น Badge แยกประเภท User / Assistant / Staff ด้วยสีที่แตกต่างกัน |
| FR-CL-003 | ระบบต้องแสดง Rating (Like/Dislike) สำหรับข้อความของบอทที่ถูกให้คะแนน และแสดงค่าว่างเมื่อไม่มี rating |
| FR-CL-004 | ระบบต้องให้ผู้ใช้กรองข้อมูลตาม Owner ได้ โดยมีค่าเริ่มต้นเป็น All |
| FR-CL-005 | ระบบต้องให้ผู้ใช้ค้นหาข้อมูลจากเนื้อหาข้อความ (Message content) และข้อมูลบริษัท (Company) ได้ |
| FR-CL-006 | ระบบต้องเปิดหน้ารายละเอียดข้อความ (detail modal) แบบ read-only เมื่อผู้ใช้คลิกที่แถวในตาราง |
| FR-CL-007 | ระบบต้องแสดงรายละเอียดข้อความในหน้า detail ประกอบด้วย Owner, Date/Time, Company, Session ID, Message เต็ม และ Rating |
| FR-CL-008 | ระบบต้องแสดงสถานะ Empty, Loading และ Error ของตารางประวัติได้อย่างเหมาะสม |

### 2.4.3 Business Rules

| **ID** | **Rule** |
|----|----|
| BR-CL-001 | ข้อมูลทั้งหน้าเป็น read-only ไม่อนุญาตให้แก้ไขหรือลบข้อความ |
| BR-CL-002 | Owner ต้อง map ค่าจากระบบ ได้แก่ User=customer, Assistant=bot, Staff=staff |
| BR-CL-003 | Rating จะมีเฉพาะข้อความของบอทเท่านั้น หากไม่มีการให้คะแนนให้แสดงเป็นค่าว่างหรือ "–" |
| BR-CL-004 | คอลัมน์ Message ในตารางต้องแสดงแบบ preview ตัดสั้น (ellipsis) ส่วนในหน้ารายละเอียดต้องแสดงข้อความเต็ม |
| BR-CL-005 | Company ต้องแสดงชื่อบริษัทและรหัสบริษัทรวมอยู่ในฟิลด์เดียวกัน |

### 2.4.4 Screen Specification

(รูปที่ n หน้าประวัติการสนทนา)

<img src="./.claude/skills/meowskills-docx/output/.media/media/image4.png" style="width:5.90551in;height:4.10105in" />

ตารางรายละเอียดของหน้าจอ

| **Field** | **Type** | **Required** | **Editable** | **Default** | **Description** |
|----|----|----|----|----|----|
| Filters / Toolbar (CL-2) |  |  |  |  |  |
| Owner filter | Dropdown | N | N | All | ตัวกรองตามประเภทผู้ส่ง (User/Assistant/Staff) เลือกได้ 1 ค่า |
| Search | Textbox | N | N | \- | ช่องค้นหาในเนื้อหาข้อความและข้อมูลบริษัท มี debounce และสามารถล้างค่าได้ |
| List — Columns (CL-1) |  |  |  |  |  |
| Date/Time | DateTime | N | N | \- | วันที่และเวลาของข้อความ (messages.created_at) เรียงลำดับได้ |
| Owner | Badge | N | N | \- | ประเภทผู้ส่ง User / Assistant / Staff แสดงสีต่างกันตาม owner |
| Company | Label | N | N | \- | ชื่อบริษัทและรหัสบริษัทในฟิลด์เดียว เรียงลำดับได้ |
| Message | Label | N | N | \- | เนื้อหาข้อความแบบ preview ตัดสั้น (ellipsis) คลิกแถวเพื่อเปิดรายละเอียด |
| Rating | Badge/Icon | N | N | \- | Like / Dislike สำหรับข้อความบอทที่ถูกให้คะแนน ว่าง = ไม่มี rating |
| Detail (CL-3) |  |  |  |  |  |
| Owner | Badge | Y | N | \- | ประเภทผู้ส่ง User / Assistant / Staff สีเดียวกับคอลัมน์ |
| Date/Time | DateTime | Y | N | \- | วันที่และเวลาเต็มของข้อความ |
| Company | Label | Y | N | \- | ชื่อบริษัทและรหัสบริษัทในฟิลด์เดียว |
| Session ID | Label | N | N | \- | รหัสอ้างอิงบทสนทนา (messages.conversation_id) |
| Message | Markdown | Y | N | \- | เนื้อหาข้อความแบบเต็ม (ไม่ตัด) |
| Rating | Badge/Icon | N | N | \- | Like / Dislike หรือ "–" ถ้าไม่มี มีเฉพาะข้อความบอท |

### 2.4.5 Validation Rules

| **Field** | **Validation** | **Error Message** |
|-----------|----------------|-------------------|
| \-        | \-             | \-                |

### 2.4.6 Exception Handling

| **Scenario**                  | **System Response**                  |
|-------------------------------|--------------------------------------|
| ไม่พบผลลัพธ์หรือตัวกรองไม่ตรงกับข้อมูล | แสดงข้อความ "ไม่พบประวัติข้อความ"         |
| อยู่ระหว่างการโหลดข้อมูล           | แสดง skeleton หรือ spinner ระหว่างโหลด |
| เกิดข้อผิดพลาดในการโหลดข้อมูล      | แสดงข้อความ error พร้อมปุ่มลองใหม่        |

## **2.5 \[Chatbot\] Knowledge Base**

### 2.5.1 Overview

หน้า Knowledge Base เป็นศูนย์กลางการจัดการฐานความรู้แบบ RAG (Retrieval-Augmented Generation) ของ Chatbot ทั้งหมดในหน้าเดียว ประกอบด้วยการจัดการเอกสาร (Documents), การแก้ไขเอกสารแบบ inline (Document Editor), การจัดการหมวดหมู่ (Categories) และการทดสอบการค้นคืน (Test Query) โดยแบ่งเป็นแท็บภายในหน้าเดียวกัน ผู้ดูแลระบบสามารถอัปโหลดไฟล์เอกสาร (.txt / .md / .docx) เพื่อสกัดเป็นข้อความล้วน (pure text) แล้วระบบจะทำการแบ่ง chunk และสร้าง embedding เพื่อใช้ค้นคืนความรู้ประกอบการตอบของบอท เมื่อมีการแก้ไขเนื้อหาเอกสาร ระบบจะทำเครื่องหมายสถานะเป็น out_of_sync เพื่อระบุว่าต้องสร้าง embedding ใหม่ (re-embed) ก่อนใช้งานจริง ทั้งนี้ Categories ใช้ควบคุมขอบเขตความรู้ (เปิด/ปิดตามหมวด) และ Test Query ใช้ตรวจสอบคุณภาพการค้นคืนเชิงความหมายก่อนนำไปใช้งาน

### 2.5.2 Functional Requirement

| **ID** | **Requirement** |
|----|----|
| FR-KB-001 | ระบบต้องแสดงรายการเอกสารในรูปแบบตาราง โดยมีคอลัมน์ Title, Chunks, Updated และ Status พร้อมรองรับการค้นหาตาม Title และกรองตามหมวดหมู่ |
| FR-KB-002 | ระบบต้องรองรับการเลือกหลายแถว (multi-select) และลบเอกสารหลายรายการพร้อมกัน โดยต้องมีการยืนยันก่อนลบ |
| FR-KB-003 | ระบบต้องรองรับการอัปโหลด/ลากวางไฟล์ประเภท .txt, .md (markdown) และ .docx แล้วสกัดเนื้อหาเป็นข้อความล้วน (pure text) โดยไม่จัดเก็บไฟล์ต้นฉบับ |
| FR-KB-004 | ระบบต้องแสดงและให้แก้ไขข้อความที่สกัดได้ก่อนบันทึก พร้อมแสดงตัวนับจำนวนอักษร และกำหนดชื่อเอกสาร (Title) โดยค่าเริ่มต้นเป็นชื่อไฟล์ |
| FR-KB-005 | ระบบต้องแสดงสถานะเอกสาร (Document Status) ได้แก่ converting, embedding, ready, failed, out_of_sync เพื่อสะท้อนว่าเอกสารต้อง re-embed หรือไม่ |
| FR-KB-006 | ระบบต้องเปิดโหมด Document Editor แบบ inline เมื่อคลิกแถวเอกสาร โดยมีแท็บ Edit Markdown และ View Chunks พร้อมสวิตช์เปิด/ปิดใช้งานเอกสาร |
| FR-KB-007 | ระบบต้องบันทึกเนื้อหาเอกสาร (Save) แล้วตั้งสถานะเป็น out_of_sync เพื่อระบุว่าต้องสร้าง embedding ใหม่ |
| FR-KB-008 | ระบบต้องแสดงรายการ chunk (chunk_index + content) ของเอกสารในแท็บ View Chunks แบบอ่านอย่างเดียว |
| FR-KB-009 | ระบบต้องประเมิน (Estimate) จำนวนโทเคนและค่าใช้จ่าย embedding โดยประมาณก่อนสั่ง re-embed |
| FR-KB-010 | ระบบต้องรองรับการสั่ง Re-embed เพื่อสร้าง embedding ใหม่ โดยระหว่างดำเนินการสถานะเป็น embedding และเมื่อเสร็จเปลี่ยนเป็น ready |
| FR-KB-011 | ระบบต้องรองรับการจัดการหมวดหมู่ (Categories) แบบ CRUD ประกอบด้วย name, description และ enabled |
| FR-KB-012 | ระบบต้องใช้สถานะ enabled ของหมวดหมู่และเอกสารในการควบคุมขอบเขตความรู้ที่ใช้ในการค้นคืน RAG |
| FR-KB-013 | ระบบต้องรองรับการทดสอบการค้นคืนเชิงความหมาย (Test Query) โดยรับคำค้นและแสดงผลลัพธ์เป็น Document, Chunk index, Chunk content และ % ความเกี่ยวข้อง เรียงจากมากไปน้อย |

### 2.5.3 Business Rules

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th><strong>ID</strong></th>
<th><strong>Rule</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>BR-KB-001</td>
<td>การอัปโหลดต้องรับเฉพาะไฟล์ .txt / .md / .docx เท่านั้น และเก็บผลลัพธ์เป็นข้อความล้วน (pure text) โดยไม่จัดเก็บไฟล์ต้นฉบับ</td>
</tr>
<tr>
<td>BR-KB-002</td>
<td>ความยาวเนื้อหาเอกสารต้องไม่เกิน maxDocumentChars (Settings CS-1) ทั้งขั้นตอน upload และ save หากเกินต้องบล็อกการบันทึก/อัปโหลดและแจ้งจำนวนอักษรเทียบกับขีดจำกัด</td>
</tr>
<tr>
<td>BR-KB-003</td>
<td>ระบบแบ่ง chunk แบบ overlapping window ด้วยค่า chunkSize = 800 และ chunkOverlap = 100 (Settings — Vector/Retrieval)</td>
</tr>
<tr>
<td>BR-KB-004</td>
<td>Embedding ใช้โมเดล text-embedding-3-small ขนาด 1536 มิติ (dimensions)</td>
</tr>
<tr>
<td>BR-KB-005</td>
<td>เมื่อมีการแก้ไขเนื้อหาเอกสารแล้ว Save ระบบต้องตั้งสถานะเป็น out_of_sync เพื่อ flag ว่าต้อง re-embed ก่อนใช้งานจริง</td>
</tr>
<tr>
<td>BR-KB-006</td>
<td>• การ Re-embed ต้องผ่านลำดับสถานะ embedding<br />
• ready และ pipeline การประมวลผล (convert<br />
• chunk<br />
• embed<br />
• store) เป็นงานฝั่งเซิร์ฟเวอร์ (server-side)</td>
</tr>
<tr>
<td>BR-KB-007</td>
<td>ค่าใช้จ่าย embedding โดยประมาณคำนวณจาก จำนวนโทเคน × estimatedEmbeddingPricePer1kTokens (Settings CS-2) โดยค่าเริ่มต้น $0.00002 ต่อ 1,000 โทเคน</td>
</tr>
<tr>
<td>BR-KB-008</td>
<td>เอกสารหรือหมวดหมู่ที่ตั้งค่า enabled = ปิด ต้องถูกตัดออกจากขอบเขตการค้นคืน RAG</td>
</tr>
<tr>
<td>BR-KB-009</td>
<td>การค้นคืน (retrieval) ใช้ pgvector cosine similarity โดยกรองเฉพาะรายการที่ enabled และผ่าน similarityThreshold = 0.2, คืนผลสูงสุด topK = 5 และ rerank เป็น optional (ค่าเริ่มต้น false)</td>
</tr>
<tr>
<td>BR-KB-010</td>
<td>ชื่อหมวดหมู่ (Category name) ต้องไม่ซ้ำกัน และหมวดหมู่ใหม่มีค่าเริ่มต้น enabled = เปิด</td>
</tr>
<tr>
<td>BR-KB-011</td>
<td>Document Editor เป็นโหมดแก้ไข inline ที่เปิดจากรายการเอกสาร ไม่ใช่หน้าแยก; Documents, Categories และ Test Query เป็นแท็บภายในหน้าเดียวกัน</td>
</tr>
</tbody>
</table>

### 2.5.4 Screen Specification

(รูปที่ n หน้าฐานความรู้)

<img src="./.claude/skills/meowskills-docx/output/.media/media/image5.png" style="width:5.90551in;height:4.10105in" />

ตารางรายละเอียดของหน้าจอ

| **Field** | **Type** | **Required** | **Editable** | **Default** | **Description** |
|----|----|----|----|----|----|
| Documents — Toolbar / Filters (KB-1) |  |  |  |  |  |
| Search | Textbox | N | Y | \- | ช่องค้นหาเอกสารตาม Title แบบ debounce กรองรายการทันที |
| Category filter | Dropdown | N | Y | \- | ตัวกรองตามหมวดหมู่ที่เปิดใช้งาน มีตัวเลือก "All" และรายชื่อหมวด |
| Multi-select rows | Checkbox | N | Y | \- | เลือกได้หลายแถว หัวตารางเป็น select-all |
| Delete selected | Button | N | N | \- | ลบเอกสารหลายรายการพร้อมกัน ปิดใช้งานเมื่อไม่มีแถวถูกเลือก และต้องยืนยันก่อนลบ |
| Documents — Upload (KB-2) |  |  |  |  |  |
| Upload | Button | Y | N | \- | ปุ่มมุมขวาบนเพื่อเปิด panel/modal อัปโหลด |
| File drop / upload | FileUpload (drag-and-drop) | Y | Y | \- | ลากวางหรือเลือกไฟล์ รับเฉพาะ .txt / .md / .docx สกัดเป็นข้อความล้วน |
| Extracted text | Textarea | Y | Y | \- | ข้อความที่สกัดจากไฟล์ แก้ไขได้ก่อนบันทึก แสดงตัวนับอักษร ต้องไม่ว่างและไม่เกินขีดจำกัด |
| Title | Textbox | Y | Y | Filename | ชื่อเอกสาร ต้องไม่ว่าง |
| Category | Dropdown | N | Y | \- | ผูกเอกสารกับหมวดหมู่ |
| Documents — Columns (KB-1 / KB-3) |  |  |  |  |  |
| Title | Link | N | N | \- | ชื่อเอกสาร คลิกแถว/ลิงก์เพื่อเข้าโหมด Document Editor |
| Chunks | Number | N | N | \- | จำนวน chunk ที่ embed แล้ว |
| Updated | DateTime | N | N | \- | เวลาแก้ไขล่าสุดของเอกสาร |
| Status | Badge | N | N | \- | สถานะเอกสาร converting/embedding/ready/failed/out_of_sync แสดงสีต่างกัน; out_of_sync/failed เตือนต้อง re-embed |
| Document Editor — Header (KB-4) |  |  |  |  |  |
| Title | Textbox | Y | Y | \- | ชื่อเอกสารที่แก้ไขได้ ต้องไม่ว่าง |
| Status | Badge | N | N | \- | สถานะปัจจุบันของเอกสาร (อ่านอย่างเดียว) |
| Enable / Disable | Toggle | Y | Y | \- | เปิด/ปิดใช้งานเอกสาร; ปิด = ตัดออกจากขอบเขต RAG |
| Document Editor — Edit Markdown (KB-5) |  |  |  |  |  |
| Markdown editor | Markdown | Y | Y | \- | เนื้อหาเอกสาร ต้องไม่ว่างและไม่เกิน maxDocumentChars; แสดงตัวนับอักษร และเมื่อแก้ไขจะ flag ว่าต้อง re-embed |
| Document Editor — View Chunks (KB-4) |  |  |  |  |  |
| Chunk list | Table (read-only) | N | N | \- | แสดง chunk_index และ content ต่อ chunk แบบอ่านอย่างเดียว |
| Document Editor — Estimate (KB-6) |  |  |  |  |  |
| Estimated tokens | Number | N | N | \- | จำนวนโทเคนโดยประมาณก่อน re-embed |
| Estimated cost | Money | N | N | \$0.00002/1k | ค่าใช้จ่าย embedding โดยประมาณ = tokens × estimatedEmbeddingPricePer1kTokens |
| Save | Button | N | N | \- | บันทึกเนื้อหา แล้วตั้งสถานะ out_of_sync; บล็อกเมื่อความยาวเกิน maxDocumentChars |
| Estimate | Button | N | N | \- | แสดงจำนวนโทเคนและค่าใช้จ่ายโดยประมาณ |
| Re-embed | Button | N | N | \- | สั่งสร้าง embedding ใหม่ ระหว่างทำสถานะ embedding เสร็จแล้ว ready |
| Categories — List (KB-8) |  |  |  |  |  |
| Name | Link | N | N | \- | ชื่อหมวดหมู่ คลิกเพื่อเข้าแก้ไขในฟอร์ม |
| Description | Label | N | N | \- | คำอธิบายสั้นของหมวดหมู่ |
| Enabled | Toggle | N | Y | \- | เปิด/ปิดหมวด ควบคุมขอบเขต RAG |
| Categories — Form (KB-8) |  |  |  |  |  |
| Name | Textbox | Y | Y | \- | ชื่อหมวดหมู่ ต้องไม่ว่างและไม่ซ้ำ |
| Description | Textarea | N | Y | \- | คำอธิบายหมวดหมู่ |
| Enabled | Toggle | Y | Y | On | เปิด/ปิดใช้งานหมวด |
| Test Query — Input (KB-9) |  |  |  |  |  |
| Query | Textbox | Y | Y | \- | ช่องพิมพ์คำค้น ต้องไม่ว่างก่อน run |
| Run | Button | Y | N | \- | สั่งค้นคืน ปิดใช้งานเมื่อคำค้นว่างหรือกำลังค้น |
| Test Query — Results (KB-9) |  |  |  |  |  |
| Document | Link/Label | N | N | \- | ชื่อเอกสารต้นทางของ chunk |
| Chunk index | Number | N | N | \- | ตำแหน่ง chunk ในเอกสาร |
| Chunk content | Label/Markdown | N | N | \- | ข้อความ chunk ที่ match คำค้น |
| Relevance % | Badge/Number | N | N | \- | % ความเกี่ยวข้อง (cosine similarity) เรียงจากมากไปน้อย |

### 2.5.5 Validation Rules

| **Field** | **Validation** | **Error Message** |
|----|----|----|
| File drop / upload | รับเฉพาะไฟล์ .txt / .md / .docx เท่านั้น | ไฟล์ประเภทนี้ไม่รองรับ กรุณาอัปโหลดไฟล์ .txt, .md หรือ .docx |
| Extracted text | ต้องมีข้อความหลังสกัด (non-empty) | ไม่พบเนื้อหาในไฟล์ กรุณาตรวจสอบไฟล์อีกครั้ง |
| Extracted text / Markdown editor | ความยาวต้องไม่เกิน maxDocumentChars (Settings CS-1) | เนื้อหายาวเกินกำหนด ({count}/{limit} อักษร) กรุณาลดความยาวก่อนบันทึก |
| Title (Upload / Editor) | ต้องไม่ว่าง (non-empty) | กรุณาระบุชื่อเอกสาร |
| Category Name | ต้องไม่ว่างและไม่ซ้ำกับหมวดที่มีอยู่ | ชื่อหมวดหมู่ต้องไม่ว่างและต้องไม่ซ้ำ |
| Query (Test Query) | ต้องไม่ว่างก่อนกด Run | กรุณาพิมพ์คำค้นก่อนกดค้นหา |

### 2.5.6 Exception Handling

| **Scenario** | **System Response** |
|----|----|
| การสกัดข้อความจากไฟล์ล้มเหลว (แปลงไฟล์ไม่สำเร็จ) | ตั้งสถานะเอกสารเป็น failed และแสดงข้อความแจ้งข้อผิดพลาดพร้อมปุ่มลองใหม่ ไม่บันทึกเอกสาร |
| การสร้าง embedding / re-embed ล้มเหลว | ตั้งสถานะเป็น failed, คงเนื้อหาเดิมไว้, แสดงข้อความแจ้งเตือนว่าต้อง re-embed ใหม่ พร้อมปุ่มลองใหม่ |
| บันทึกเนื้อหาเกิน maxDocumentChars | บล็อกการบันทึก/อัปโหลด และแจ้งจำนวนอักษรเทียบขีดจำกัด ({count}/{limit}) |
| เอกสารไม่มี chunk (View Chunks ว่าง) | แสดงข้อความ "ยังไม่มี chunk — กรุณา Re-embed เพื่อสร้าง chunk" ในแท็บ View Chunks |
| Test Query ไม่พบผลลัพธ์ที่ตรง (ต่ำกว่า threshold) | แสดงข้อความ "ไม่พบผลลัพธ์ที่เกี่ยวข้อง" และแนะนำให้ปรับคำค้นหรือตรวจสอบว่าเอกสาร/หมวดเปิดใช้งาน |
| การค้นคืน (Run) ล้มเหลว / เกิดข้อผิดพลาดฝั่งเซิร์ฟเวอร์ | แสดงแถบ error พร้อมปุ่มลองใหม่ และคงคำค้นเดิมไว้ |
| ลบเอกสาร/หมวดหมู่ไม่สำเร็จ | แจ้งข้อผิดพลาดและคงรายการเดิมไว้ ไม่เปลี่ยนแปลงข้อมูล |
| โหลดรายการเอกสาร/หมวดหมู่ล้มเหลว | แสดงแถบ error พร้อมปุ่มลองใหม่ แทนการแสดงตารางว่าง |

## 2.6 \[**Chatbot\] Skills**

### 2.6.1 Overview

หน้า Skills เป็นหน้าจัดการทักษะและเครื่องมือทางธุรกิจ (tool-use) ที่บอทสามารถเรียกใช้งานได้ โดยเปิดให้ทีม Back Office กำหนดและปรับแต่งได้เอง แต่ละ Skill ประกอบด้วยชื่อ เงื่อนไขการใช้งาน (When to use) คำสั่ง (Instructions) สถานะเปิด/ปิด และลำดับความสำคัญ (Priority) ระบบรองรับการค้นหา การเปิด/ปิดใช้งานรายแถว และการแทรก tool chip (get\_\*) ลงในช่อง Instructions เพื่อให้คำสั่งและเครื่องมืออยู่ในช่องเดียวกัน เบื้องหลังมี Skill Router ที่ให้ LLM เลือก Skill ที่ตรงกับบริบทตามจำนวนที่กำหนดใน maxActiveSkills แล้วนำไปต่อกับ system prompt

### 2.6.2 Functional Requirement

| **ID** | **Requirement** |
|----|----|
| FR-SK-001 | ระบบต้องแสดงรายการ Skills ทั้งหมดในรูปแบบตาราง พร้อมคอลัมน์ Name, When to use, Enabled, Priority และ Actions |
| FR-SK-002 | ระบบต้องรองรับการสร้าง แก้ไข และลบ Skill (CRUD) ผ่าน Form modal โดยแต่ละ Skill ประกอบด้วย name, whenToUse, instructions, enabled และ priority |
| FR-SK-003 | ระบบต้องรองรับการค้นหา Skill จากชื่อ (name) และเงื่อนไขการใช้งาน (whenToUse) โดยมี debounce บนช่องค้นหา |
| FR-SK-004 | ระบบต้องเปิด/ปิดการใช้งาน Skill รายแถว (Enabled toggle) และอัปเดตผลทันที |
| FR-SK-005 | ระบบต้องให้ผู้ใช้กำหนดลำดับความสำคัญ (Priority) ของแต่ละ Skill เพื่อจัดลำดับการเลือกใช้งาน |
| FR-SK-006 | ระบบต้องรองรับการแทรก tool chip (get\_\*) จาก tools registry ลงในช่อง Instructions ณ ตำแหน่ง cursor เพื่อให้คำสั่งและ tool reference อยู่ในช่องเดียวกัน |
| FR-SK-007 | ระบบต้องปิดปุ่ม Save จนกว่าจะกรอกฟิลด์บังคับครบ (name, whenToUse, instructions) และต้องยืนยันก่อนลบ Skill |
| FR-SK-008 | ระบบต้องส่งเฉพาะ Skill ที่ enabled ให้ Skill Router เลือกใช้ตามลำดับความสำคัญและจำกัดจำนวนตาม maxActiveSkills |

### 2.6.3 Business Rules

| **ID** | **Rule** |
|----|----|
| BR-SK-001 | ชื่อ Skill (Name) ต้องไม่ซ้ำกันภายในระบบ |
| BR-SK-002 | Skill Router จะเลือกใช้เฉพาะ Skill ที่มีสถานะ Enabled = เปิด เท่านั้น |
| BR-SK-003 | การจัดลำดับการเลือกใช้ Skill อ้างอิงตามค่า Priority (เลขลำดับความสำคัญ) |
| BR-SK-004 | Skill Router จำกัดจำนวน Skill ที่ active พร้อมกันตามค่า maxActiveSkills (default 3) ซึ่งตั้งค่าที่หน้า Settings (CS) ไม่ใช่หน้านี้ |
| BR-SK-005 | ช่อง Instructions เก็บทั้งคำสั่ง (prose) และ tool references (chips) ในช่องเดียวกัน เพื่อให้ระบบทราบทั้งวิธีทำและ tool ที่ต้องเรียก |
| BR-SK-006 | tool chip เลือกได้จาก LangChain tools registry (get\_\*) เท่านั้น โดยใน POC registry ยังว่าง (CHG-C03) จึงยังไม่มี tool ให้แทรก |
| BR-SK-007 | Skill Router เป็น system behavior หลังบ้าน ไม่ใช่ field ที่แสดง/แก้ไขบนหน้านี้ |

### 2.6.4 Screen Specification

(รูปที่ n หน้าจัดการ Skills)

<img src="./.claude/skills/meowskills-docx/output/.media/media/image6.png" style="width:5.90551in;height:4.10105in" />

ตารางรายละเอียดของหน้าจอ

| **Field** | **Type** | **Required** | **Editable** | **Default** | **Description** |
|----|----|----|----|----|----|
| Toolbar (SK-1) |  |  |  |  |  |
| Search | Textbox | N | Y | \- | ช่องค้นหาบนหัวตาราง กรองจาก name/whenToUse พร้อม debounce |
| New Skill | Button | Y | N | \- | เปิด Form modal สำหรับสร้าง Skill ใหม่ |
| List Columns (SK-1/SK-2) |  |  |  |  |  |
| Name | Label | Y | N | \- | ชื่อ Skill (ตัวหนา) |
| When to use (preview) | Label | N | N | \- | เงื่อนไขการใช้งาน แสดงแบบตัดข้อความ 1–2 บรรทัด (truncate) |
| Enabled | Toggle | N | N | \- | เปิด/ปิดใช้งาน Skill ในแถว อัปเดตทันที |
| Priority | Number | N | N | \- | เลขลำดับความสำคัญ (SK-2) |
| Actions | IconButton | N | N | \- | ปุ่ม Edit (เปิด modal) และ Delete (ยืนยันก่อนลบ) |
| Form — Skill fields (SK-1) / Insert tool (SK-3) |  |  |  |  |  |
| Name | Textbox | Y | Y | \- | ชื่อ Skill (ต้องไม่ว่างและไม่ซ้ำ) |
| When to use | Textarea | Y | Y | \- | คำอธิบายเงื่อนไขให้ Skill Router เลือกใช้ (SK-4) |
| Instructions (+ tools) | Textarea | Y | Y | \- | ช่องเดียวเก็บทั้งคำสั่ง (prose) และ tool references (chips) แทรก tool chip เข้าไปในข้อความได้ |
| Insert tool (chip picker) | Chip picker | N | Y | \- | คลิก chip เพื่อแทรก tool reference (get\_\*) ลงใน Instructions ณ ตำแหน่ง cursor (registry ว่างใน POC — CHG-C03) |
| Enabled | Toggle | N | Y | On | เปิด/ปิด Skill |
| Priority | Number | N | Y | \- | ลำดับความสำคัญ เป็นจำนวนเต็ม (SK-2) |

### 2.6.5 Validation Rules

| **Field** | **Validation** | **Error Message** |
|----|----|----|
| Name | ต้องไม่ว่าง (non-empty) | กรุณาระบุชื่อ Skill |
| Name | ต้องไม่ซ้ำกับ Skill ที่มีอยู่ (unique) | ชื่อ Skill นี้ถูกใช้งานแล้ว กรุณาใช้ชื่ออื่น |
| When to use | ต้องไม่ว่าง (non-empty) | กรุณาระบุเงื่อนไขการใช้งาน (When to use) |
| Instructions (+ tools) | ต้องไม่ว่าง (non-empty) | กรุณาระบุคำสั่ง (Instructions) |
| Priority | ต้องเป็นจำนวนเต็ม (integer) | ลำดับความสำคัญต้องเป็นตัวเลขจำนวนเต็ม |
| Save (ปุ่ม) | เปิดใช้งานได้เมื่อกรอก name, whenToUse, instructions ครบ | กรุณากรอกข้อมูลที่จำเป็นให้ครบก่อนบันทึก |

### 2.6.6 Exception Handling

| **Scenario** | **System Response** |
|----|----|
| ไม่มี Skill ในระบบ (Empty) | แสดงข้อความว่างพร้อมปุ่ม New Skill (POC มี seed 9 skills) |
| กำลังโหลดรายการ Skills (Loading) | แสดง skeleton แถวตาราง |
| โหลดรายการ Skills ล้มเหลว (Error) | แสดงแถบ error พร้อมปุ่ม retry |
| กรอกชื่อ Skill ซ้ำ | แสดง error message และไม่บันทึกจนกว่าจะแก้ไขชื่อ |
| กดบันทึกขณะฟิลด์บังคับไม่ครบ | ปุ่ม Save ยังคงถูก disable ไม่สามารถบันทึกได้ |
| กดลบ Skill | แสดง dialog ยืนยันก่อนลบ หากยกเลิกจะไม่ลบข้อมูล |
| แทรก tool chip ขณะ registry ว่าง (POC) | ไม่มี tool chip ให้เลือก (CHG-C03) ระบบซ่อน/ปิดการใช้งาน chip picker |
| กด Cancel บน Form modal | ปิด modal โดยไม่บันทึกการเปลี่ยนแปลง |

## 2.7 \[**Chatbot\] Guardrails**

### 2.7.1 Overview

หน้า Guardrails ใช้กำหนดกติกากันความเสี่ยง (guardrails) ที่ระบบจะประเมินก่อนขั้นตอน RAG/agent เพื่อควบคุมประเภทคำถามที่ chatbot ไม่ควรตอบตรง ๆ โดยแต่ละกติกาสามารถกำหนดการทำงานเป็น deflect (ตอบด้วยข้อความที่กำหนดแล้วจบ) หรือ escalate (ตอบพร้อมส่งต่อเจ้าหน้าที่) ระบบใช้ LLM จำแนกว่าข้อความของลูกค้าตรงกับกติกาใด และเลือกกติกาที่มี priority น้อยที่สุดที่ตรงก่อน (first-match-wins) แล้วตัดจบทันที ผู้ดูแลระบบสามารถสร้าง แก้ไข ลบ และเปิด/ปิดการใช้งานแต่ละกติกาได้ โดย POC จะมี seed เริ่มต้น 9 กติกา

### 2.7.2 Functional Requirement

| **ID** | **Requirement** |
|----|----|
| FR-GR-001 | ระบบต้องแสดงรายการ guardrail ทั้งหมดในรูปแบบตาราง พร้อมคอลัมน์ Name, When to use (preview), Action, Enabled และ Priority |
| FR-GR-002 | ระบบต้องรองรับการสร้าง guardrail ใหม่ผ่าน Form modal โดยกรอกข้อมูล name, whenToUse, action, message, enabled และ priority |
| FR-GR-003 | ระบบต้องรองรับการแก้ไขและลบ guardrail โดยการลบต้องมีการยืนยันก่อน |
| FR-GR-004 | ระบบต้องรองรับการเปิด/ปิด (enabled) แต่ละกติกาแบบ inline จากตาราง โดยกติกาที่ปิดจะถูกข้ามในการประเมิน |
| FR-GR-005 | ระบบต้องค้นหา guardrail ตาม name หรือ whenToUse ผ่านช่องค้นหาเหนือตาราง |
| FR-GR-006 | ระบบต้องประเมิน guardrails ก่อนขั้นตอน RAG/agent โดยใช้ LLM จำแนกจากค่า whenToUse |
| FR-GR-007 | ระบบต้องเลือกกติกาที่ priority น้อยที่สุดที่ตรงเงื่อนไขก่อน (first-match-wins) แล้วตัดจบการประมวลผลทันที |
| FR-GR-008 | เมื่อ action = deflect ระบบต้องตอบลูกค้าด้วย message ที่กำหนด แล้วจบโดยคงสถานะสนทนาเดิม |
| FR-GR-009 | เมื่อ action = escalate ระบบต้องตอบด้วย message ต่อท้ายด้วย autoAckMessage ตั้งสถานะเป็น ESCALATED และระบุ reason เป็น guardrail |

### 2.7.3 Business Rules

| **ID** | **Rule** |
|----|----|
| BR-GR-001 | Guardrail gate ต้องทำงานก่อน RAG/agent เสมอ และใช้ LLM จำแนกจากข้อความ whenToUse |
| BR-GR-002 | เมื่อมีกติกาตรงเงื่อนไข ระบบใช้หลัก first-match-wins โดยกติกาที่มีค่า priority น้อยกว่าถูกประเมินก่อนและกติกาแรกที่ตรงเป็นผู้ชนะ จากนั้นตัดจบทันที |
| BR-GR-003 | กติกาที่ enabled = N ต้องถูกข้ามในการประเมินทั้งหมด |
| BR-GR-004 | action = deflect ต้องตอบด้วย message แล้วจบ โดยไม่เปลี่ยนสถานะสนทนา |
| BR-GR-005 | action = escalate ต้องตอบด้วย message + autoAckMessage (จาก Settings §Handover) ตั้งสถานะ ESCALATED และ reason = guardrail |
| BR-GR-006 | autoAckMessage ไม่ใช่ field ในฟอร์ม guardrail แต่ดึงมาจากการตั้งค่า Handover |
| BR-GR-007 | ชื่อ (Name) ของ guardrail ต้องไม่ซ้ำกันภายในระบบ |
| BR-GR-008 | การปิดจำนวนสต็อก (CC-6 / CHG-C09) จัดการที่ inventory tool ที่คืนค่า boolean เท่านั้น ไม่ต้องมี guardrail แยก |
| BR-GR-009 | POC มี seed เริ่มต้น 9 กติกา ได้แก่ Sensitive Personal Data, Competitor Pricing, Off-topic, Legal/Contract Advice, Credit Limit Increase, Refund/Chargeback, Abusive Language, Medical/Safety Claims และ Discount Negotiation |

### 2.7.4 Screen Specification

(รูปที่ n หน้าจัดการ Guardrails — มุมมองรายการ (บน) และมุมมองฟอร์ม (ล่าง))

<img src="./.claude/skills/meowskills-docx/output/.media/media/image21.png" style="width:4.72441in;height:4.64887in" />

<img src="./.claude/skills/meowskills-docx/output/.media/media/image7.png" style="width:5.90551in;height:4.10105in" />

ตารางรายละเอียดของหน้าจอ

| **Field** | **Type** | **Required** | **Editable** | **Default** | **Description** |
|----|----|----|----|----|----|
| List — Toolbar (GR-1) |  |  |  |  |  |
| Search | Textbox | N | Y | \- | ช่องค้นหาเหนือตาราง ค้นตาม name / whenToUse |
| New Guardrail | Button | Y | N | \- | ปุ่มขวาบน เปิด Form modal สำหรับสร้างกติกาใหม่ |
| List — Columns |  |  |  |  |  |
| Name | Label | Y | N | \- | ชื่อกติกา (guardrail.name) |
| When to use (preview) | Label | N | N | \- | คำอธิบายเงื่อนไข ตัดข้อความ 1 บรรทัด (truncate + tooltip เต็ม) |
| Action | Badge | N | N | \- | deflect (เทา/น้ำเงิน) / escalate (amber) |
| Enabled | Toggle | N | Y | \- | เปิด/ปิด inline; เมื่อปิด gate จะข้ามกติกานี้ |
| Priority | Number | Y | N | \- | เลขลำดับการประเมิน; ค่าน้อย = ประเมินก่อน (first-match) |
| Actions | IconButton | N | N | \- | Edit (เปิด modal) / Delete (ยืนยันก่อนลบ) |
| Form — Guardrail (GR-1/GR-3/GR-4) |  |  |  |  |  |
| Name | Textbox | Y | Y | \- | ชื่อกติกา ต้องไม่ว่างและไม่ซ้ำ |
| When to use | Textarea | Y | Y | \- | คำอธิบายเงื่อนไขที่ให้ LLM ใช้จำแนกว่าตรงกติกาหรือไม่ |
| Action | Dropdown (deflect / escalate) | Y | Y | \- | deflect = ตอบแล้วจบ (GR-3); escalate = ตอบ + ESCALATED (GR-4) |
| Message | Textarea | Y | Y | \- | ข้อความตอบกลับที่ลูกค้าเห็นเมื่อกติกาตรง |
| Enabled | Toggle | N | Y | On | ; เมื่อปิด gate จะข้ามกติกานี้ |
| Priority | Number | N | Y | \- | ลำดับการประเมิน; ค่าน้อยประเมินก่อน (first-match) |
| Form — Actions |  |  |  |  |  |
| Save | Button | Y | N | \- | ตรวจสอบ field ที่จำเป็น บันทึก แล้วปิด modal |
| Cancel | Button | N | N | \- | ปิดโดยไม่บันทึก |

### 2.7.5 Validation Rules

| **Field** | **Validation** | **Error Message** |
|----|----|----|
| Name | ต้องไม่ว่าง (non-empty) | กรุณาระบุชื่อกติกา |
| Name | ต้องไม่ซ้ำกับกติกาที่มีอยู่ | ชื่อกติกานี้มีอยู่แล้ว กรุณาใช้ชื่ออื่น |
| When to use | ต้องไม่ว่าง (non-empty) | กรุณาระบุเงื่อนไขการใช้งาน (When to use) |
| Action | ต้องเลือก 1 ค่า (deflect หรือ escalate) | กรุณาเลือก Action |
| Message | ต้องไม่ว่าง (non-empty) | กรุณาระบุข้อความตอบกลับ |
| Priority | ต้องเป็นจำนวนเต็ม (integer) | กรุณาระบุ Priority เป็นจำนวนเต็ม |

### 2.7.6 Exception Handling

| **Scenario** | **System Response** |
|----|----|
| ยังไม่มี guardrail ในระบบ | แสดง empty state พร้อมปุ่ม New Guardrail (POC: seed 9 rules) |
| กำลังโหลดข้อมูลรายการ | แสดง skeleton rows ระหว่างโหลด |
| โหลดข้อมูลไม่สำเร็จ | แสดงแถบ error พร้อมปุ่ม retry |
| บันทึกโดยข้อมูล field ที่จำเป็นไม่ครบ | ไม่บันทึก และแสดงข้อความ validation ใต้ field ที่ผิด |
| ผู้ใช้กดลบ guardrail | แสดงกล่องยืนยันก่อนลบ; ลบเมื่อผู้ใช้ยืนยันเท่านั้น |
| กติกาถูกปิด (enabled = N) | gate ข้ามกติกานี้ ไม่นำไปประเมินกับข้อความลูกค้า |
| ไม่มีกติกาใดตรงเงื่อนไข | ปล่อยให้ข้อความไหลเข้าสู่ขั้นตอน RAG/agent ตามปกติ |
| action = escalate แต่ไม่มี autoAckMessage ตั้งไว้ใน Settings | ตอบด้วย message ตั้งสถานะ ESCALATED และ reason guardrail โดยไม่ต่อ autoAckMessage |

## **2.8 \[Chatbot\] AI Chat Settings**

### 2.8.1 Overview

หน้า AI Chat Settings เป็นศูนย์รวมการตั้งค่าของแชทบอท AI ให้ทีม back office สามารถปรับค่าการทำงานได้เองผ่านหน้าจอโดยไม่ต้องแก้ไขโค้ด ครอบคลุมพารามิเตอร์การค้นคืนความรู้ (Vector / Retrieval), การตั้งค่าโมเดล LLM และ embedding, เงื่อนไขการส่งต่อเจ้าหน้าที่ (Handover), เป้าหมาย SLA พร้อมเวลาทำการ, ชุดคำถามลัด (Quick Prompts / FAQ) และการเลือกใช้งาน skill (Skill Routing) ค่าทั้งหมดถูกจัดเก็บลงตาราง settings แบบ key/value และมีค่าเริ่มต้น (default) กำหนดไว้ ค่าที่ตั้งในหน้านี้จะถูกนำไปใช้โดยหน้าอื่น เช่น Knowledge Base (re-embed), Customer Chat, SLA Report และ Skill Router

### 2.8.2 Functional Requirement

| **ID** | **Requirement** |
|----|----|
| FR-CS-001 | ระบบต้องแสดงหน้าตั้งค่า AI Chat แบบฟอร์มเดียวที่แบ่งกลุ่มการตั้งค่าเป็น Vector / Retrieval, Basic, Handover, SLA Targets + Working hours, Quick Prompts (FAQ) และ Skill Routing |
| FR-CS-002 | ระบบต้องให้ back office แก้ไขและบันทึกค่าทุกกลุ่มลงตาราง settings (key/value) ได้เองโดยไม่ต้องแก้โค้ด |
| FR-CS-003 | ระบบต้องให้ตั้งค่าพารามิเตอร์การ chunk และค้นคืน RAG ได้แก่ chunkSize, chunkOverlap, topK, similarityThreshold, rerank และ maxDocumentChars |
| FR-CS-004 | ระบบต้องให้ตั้งค่า systemPrompt, greetingMessage รวมถึง LLM provider/model/baseUrl, embedding model, ราคาโดยประมาณต่อ 1k tokens และ API key ได้ |
| FR-CS-005 | ระบบต้องให้ตั้งค่าเงื่อนไขการส่งต่อเจ้าหน้าที่ (Handover) แบบ rule-based ได้แก่ enabledTriggers, confidenceThreshold และ autoAckMessage |
| FR-CS-006 | ระบบต้องให้ตั้งค่าเป้าหมาย SLA (first-response target, resolve target) และเวลาทำการ (businessHoursEnabled, workingDays, workStartTime, workEndTime, timezone, holidays) ได้ |
| FR-CS-007 | ระบบต้องให้เพิ่ม/ลบรายการ Quick Prompts (starters) โดยแต่ละรายการประกอบด้วย label และ predefinedAnswer (optional) |
| FR-CS-008 | ระบบต้องให้ตั้งค่า maxActiveSkills ซึ่งกำหนดจำนวน skill สูงสุดที่ Skill Router เปิดใช้พร้อมกัน |
| FR-CS-009 | ระบบต้องแสดงค่า API key แบบปกปิด (masked) และไม่แสดงค่าเดิม |
| FR-CS-010 | ระบบต้องตรวจสอบความถูกต้องของค่าที่กรอกก่อนบันทึก และแสดงข้อความ error เมื่อค่าที่กรอกไม่ผ่านเงื่อนไข |

### 2.8.3 Business Rules

| **ID** | **Rule** |
|----|----|
| BR-CS-001 | ค่าเริ่มต้นของ Vector / Retrieval: chunkSize = 800 (tokens/chunk), chunkOverlap = 100, topK = 5, similarityThreshold = 0.2 (cosine ขั้นต่ำ), rerank = false |
| BR-CS-002 | maxDocumentChars ใช้จำกัดจำนวนตัวอักษรสูงสุดของเอกสารก่อน embed และถูกบังคับใช้ตอน upload/save ในหน้า Knowledge Base (KB-2/KB-5) |
| BR-CS-003 | LLM provider เป็นค่าที่ตั้งได้ (configurable) โดยมี default provider = OpenRouter, llmModel default = openai/gpt-4.1, llmBaseUrl default = openrouter.ai/api/v1 |
| BR-CS-004 | embeddingModel default = text-embedding-3-small (1536-dim) และ estimatedEmbeddingPricePer1kTokens default = 0.00002 ใช้ประเมินราคา re-embed ในหน้า KB |
| BR-CS-005 | Handover เป็นกลไก deterministic (rule-based ไม่ใช้ LLM ตัดสิน) trigger ที่รองรับคือ low_confidence, tool_failure, human_requested โดย default เปิดทั้งหมด และ confidenceThreshold default = 0.5 (ต่ำกว่านี้จะ escalate เมื่อเปิด trigger low_confidence) |
| BR-CS-006 | Escalation reasons ทั้งหมดมี 4 แบบ: low_confidence / tool_failure / human_requested (จาก CS-3) และ guardrail (จากหน้า Guardrails GR); Skills ไม่มีบทบาทในการ escalate |
| BR-CS-007 | SLA targets (first-response, resolve) เป็นค่าที่ตั้งได้ (นาที) ใช้วัดผลในหน้า SLA Report (วัด ไม่ enforce) |
| BR-CS-008 | เมื่อ businessHoursEnabled = on (default) จะนับ SLA เฉพาะเวลาทำการ; เวลานอกเวลาทำการและวันหยุด (holidays) จะไม่ถูกนับ; หากปิดจะนับแบบ 24/7 |
| BR-CS-009 | เวลาทำการ default: workingDays = จันทร์–ศุกร์, workStartTime = 08:30, workEndTime = 17:30, timezone = Asia/Bangkok |
| BR-CS-010 | Quick Prompts เป็น FAQ bot ไม่มี proactive card และไม่มี follow-up; หาก starter มี predefinedAnswer จะตอบทันทีโดยไม่เรียกบอท หากไม่มีจะส่ง label เป็นคำถามให้บอท |
| BR-CS-011 | maxActiveSkills default = 3 ใช้โดย Skill Router (SK-4) กำหนดจำนวน skill สูงสุดที่เปิดใช้พร้อมกัน |
| BR-CS-012 | การกด Save จะบันทึกค่าทุกกลุ่มลงตาราง settings (key/value) พร้อมกัน |

### 2.8.4 Screen Specification

(รูปที่ n หน้าตั้งค่า AI Chat)

<img src="./.claude/skills/meowskills-docx/output/.media/media/image8.png" style="width:5.90551in;height:4.10105in" />

ตารางรายละเอียดของหน้าจอ

| **Field** | **Type** | **Required** | **Editable** | **Default** | **Description** |
|----|----|----|----|----|----|
| Vector / Retrieval (CS-1) |  |  |  |  |  |
| chunkSize | Number | Y | Y | 800 | จำนวน tokens ต่อ chunk |
| chunkOverlap | Number | Y | Y | 100 | จำนวน tokens ที่ซ้อนกันระหว่าง chunk |
| topK | Number | Y | Y | 5 | จำนวน chunk ที่ดึงมาใช้ค้นคืน |
| similarityThreshold | Number | Y | Y | 0.2 | ค่า cosine ขั้นต่ำในการค้นคืน (0–1) |
| rerank | Toggle | Y | Y | false | เปิด/ปิดการจัดอันดับผลลัพธ์ใหม่ (rerank) |
| maxDocumentChars | Number | Y | Y | \- | จำกัดจำนวนตัวอักษรสูงสุดของเอกสารก่อน embed เพื่อกันการ embed ข้อความยาวเกินโดยไม่ตั้งใจ |
| Basic (CS-2) |  |  |  |  |  |
| systemPrompt | Textarea | Y | Y | \- | prompt หลักของบอท (รองรับหลายบรรทัด) |
| greetingMessage | Textarea | Y | Y | \- | ข้อความต้อนรับ แสดงเป็นฟองแรกใน Customer Chat (CC-9) |
| llmProvider | Dropdown/Textbox | Y | Y | openrouter | ผู้ให้บริการ LLM (configurable) |
| llmModel | Textbox | Y | Y | openai/gpt-4.1 | ชื่อโมเดลในรูปแบบ provider/model |
| llmBaseUrl | Textbox | Y | Y | openrouter.ai/api/v1 | Base URL ของ provider |
| embeddingModel | Textbox | Y | Y | text-embedding-3-small (1536-dim) | โมเดล embedding |
| estimatedEmbeddingPricePer1kTokens | Number | Y | Y | 0.00002 | ราคาโดยประมาณต่อ 1k tokens ใช้ประเมินราคา re-embed |
| apiKey | Password/masked | Y | Y | \- | API key แสดงแบบปกปิด •••• ไม่โชว์ค่าเดิม |
| Handover (CS-3) |  |  |  |  |  |
| enabledTriggers | Checkbox (multi) | Y | Y | All enabled | เงื่อนไขส่งต่อ: low_confidence / tool_failure / human_requested |
| confidenceThreshold | Number | Y | Y | 0.5 | ค่าความมั่นใจขั้นต่ำ (0–1); ต่ำกว่านี้จะ escalate |
| autoAckMessage | Textarea | Y | Y | \- | ข้อความตอบรับอัตโนมัติเมื่อมีการ escalate |
| SLA Targets (CS-4) |  |  |  |  |  |
| first-response target | Number/Duration | Y | Y | \- | เป้าหมายเวลาตอบครั้งแรก (นาที); นับเฉพาะเวลาทำการ |
| resolve target | Number/Duration | Y | Y | \- | เป้าหมายเวลาปิดเคส (นาที); นับเฉพาะเวลาทำการ |
| Working hours (CS-4) |  |  |  |  |  |
| businessHoursEnabled | Toggle | Y | Y | on | เปิด = นับ SLA เฉพาะเวลาทำการ, ปิด = นับ 24/7 |
| workingDays | Checkbox (multi) | Y | Y | Mon–Fri | วันทำการ (Mon–Sun) |
| workStartTime | Time | Y | Y | 08:30 | เวลาเริ่มทำการ (HH:mm) |
| workEndTime | Time | Y | Y | 17:30 | เวลาสิ้นสุดทำการ (HH:mm) |
| timezone | Dropdown | Y | Y | Asia/Bangkok | timezone (IANA) อ้างอิงคำนวณเวลาทำการ |
| holidays\[\] | List (date, add/remove) | N | Y | \- | วันหยุดที่ตัดออกจากการนับ SLA (optional) |
| Quick Prompts / FAQ (CS-5) |  |  |  |  |  |
| starters\[\] | List (add/remove) | N | Y | \- | รายการคำถามลัด เพิ่ม/ลบได้; แต่ละแถว = { label, predefinedAnswer? } |
| starters\[\].label | Textbox | Y | Y | \- | ข้อความบนปุ่ม starter |
| starters\[\].predefinedAnswer | Textarea | N | Y | \- | คำตอบสำเร็จรูป; ถ้ามีจะตอบทันทีไม่เรียกบอท, ถ้าว่างจะส่ง label เป็นคำถามให้บอท |
| Skill Routing (CS-6) |  |  |  |  |  |
| maxActiveSkills | Number | Y | Y | 3 | จำนวน skill สูงสุดที่ Skill Router เปิดใช้พร้อมกัน |
| Actions |  |  |  |  |  |
| Save | Button | Y | N | \- | บันทึกค่าทุกกลุ่มลงตาราง settings (key/value) |

### 2.8.5 Validation Rules

| **Field** | **Validation** | **Error Message** |
|----|----|----|
| chunkSize | integer มากกว่า 0 | กรุณาระบุ chunkSize เป็นจำนวนเต็มที่มากกว่า 0 |
| chunkOverlap | integer มากกว่าหรือเท่ากับ 0 และ น้อยกว่า chunkSize | chunkOverlap ต้องเป็นจำนวนเต็ม มากกว่าหรือเท่ากับ 0 และน้อยกว่า chunkSize |
| topK | integer มากกว่าหรือเท่ากับ 1 | กรุณาระบุ topK เป็นจำนวนเต็มตั้งแต่ 1 ขึ้นไป |
| similarityThreshold | ค่าอยู่ระหว่าง 0–1 | similarityThreshold ต้องมีค่าระหว่าง 0 ถึง 1 |
| maxDocumentChars | integer มากกว่า 0 | กรุณาระบุ maxDocumentChars เป็นจำนวนเต็มที่มากกว่า 0 |
| systemPrompt | non-empty | กรุณาระบุ system prompt |
| greetingMessage | non-empty | กรุณาระบุข้อความต้อนรับ |
| llmModel | รูปแบบ provider/model | กรุณาระบุ model ในรูปแบบ provider/model |
| llmBaseUrl | รูปแบบ URL ที่ถูกต้อง | กรุณาระบุ Base URL ให้ถูกต้อง |
| estimatedEmbeddingPricePer1kTokens | ค่า มากกว่าหรือเท่ากับ 0 | กรุณาระบุราคาต่อ 1k tokens เป็นค่าตั้งแต่ 0 ขึ้นไป |
| apiKey | non-empty | กรุณาระบุ API key |
| enabledTriggers | เลือกอย่างน้อย 1 | กรุณาเลือกเงื่อนไขการส่งต่ออย่างน้อย 1 รายการ |
| confidenceThreshold | ค่าอยู่ระหว่าง 0–1 | confidenceThreshold ต้องมีค่าระหว่าง 0 ถึง 1 |
| autoAckMessage | non-empty | กรุณาระบุข้อความตอบรับอัตโนมัติ |
| first-response target / resolve target | ค่า มากกว่า 0 | กรุณาระบุเป้าหมาย SLA เป็นค่าที่มากกว่า 0 (นาที) |
| workingDays | เลือกอย่างน้อย 1 วัน | กรุณาเลือกวันทำการอย่างน้อย 1 วัน |
| workStartTime | HH:mm และ น้อยกว่า workEndTime | เวลาเริ่มทำการต้องน้อยกว่าเวลาสิ้นสุดทำการ |
| workEndTime | HH:mm และ มากกว่า workStartTime | เวลาสิ้นสุดทำการต้องมากกว่าเวลาเริ่มทำการ |
| timezone | IANA timezone ที่ถูกต้อง | กรุณาเลือก timezone ให้ถูกต้อง |
| holidays\[\] | วันที่ไม่ซ้ำกัน | วันหยุดต้องไม่ซ้ำกัน |
| starters\[\].label | non-empty | กรุณาระบุข้อความบนปุ่ม starter |
| maxActiveSkills | integer มากกว่าหรือเท่ากับ 1 | กรุณาระบุ maxActiveSkills เป็นจำนวนเต็มตั้งแต่ 1 ขึ้นไป |

### 2.8.6 Exception Handling

| **Scenario** | **System Response** |
|----|----|
| กรอกค่าไม่ผ่านเงื่อนไข validation แล้วกด Save | ระบบไม่บันทึก และแสดงข้อความ error ที่ field ที่ไม่ผ่าน |
| chunkOverlap มากกว่าหรือเท่ากับ chunkSize | แสดง error และไม่อนุญาตให้บันทึกจนกว่าจะแก้ไข |
| workStartTime มากกว่าหรือเท่ากับ workEndTime | แสดง error ระบุว่าช่วงเวลาทำการไม่ถูกต้อง และไม่บันทึก |
| ไม่เลือก enabledTriggers หรือ workingDays เลย | แสดง error ให้เลือกอย่างน้อย 1 รายการก่อนบันทึก |
| บันทึกค่าลงตาราง settings ไม่สำเร็จ (ระบบ/DB ผิดพลาด) | แสดงข้อความแจ้งข้อผิดพลาดในการบันทึก และคงค่าที่กรอกไว้ให้ผู้ใช้ลองใหม่ |
| API key / provider ไม่ถูกต้องเมื่อเรียกใช้งานจริง | ระบบบันทึกค่าได้ แต่เมื่อบอทเรียกใช้ LLM จะ log error และเข้าเงื่อนไข tool_failure เพื่อ escalate ตามการตั้งค่า Handover |
| โหลดค่า settings เดิมไม่สำเร็จ | แสดงค่า default ของแต่ละ field และแจ้งเตือนว่าไม่สามารถโหลดค่าที่บันทึกไว้ได้ |

## **2.9 \[Chatbot\] Responsibility Management**

### 2.9.1 Overview

หน้า Responsibility Management ใช้กำหนดว่า user แต่ละคน (CS / Sales / Sales Manager) ดูแลลูกค้ารายใดโดยตรง และใครเป็นผู้ใต้บังคับบัญชาของใคร เพื่อสร้างโครงสร้างลำดับชั้น (hierarchy) ขององค์กร โครงสร้างนี้ให้สิทธิ์การมองเห็น (visibility) บทสนทนาของลูกค้าแบบ roll-up กล่าวคือ ผู้ดูแลโดยตรงและ manager ทุกชั้นเหนือขึ้นไปสามารถมองเห็นบทสนทนาได้ ทั้งนี้ RM ควบคุมเฉพาะการมองเห็น ไม่ได้จำกัดสิทธิ์การ claim — เมื่อมองเห็นแล้วสามารถ claim ได้ ข้อมูลสิทธิ์นี้จะถูกส่งต่อให้หน้า Live Conversations (LC) ใช้กรองการมองเห็นบทสนทนา

### 2.9.2 Functional Requirement

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th><strong>ID</strong></th>
<th><strong>Requirement</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>FR-RM-001</td>
<td>ระบบต้องแสดงรายการ Responsibility ทั้งหมดในรูปแบบตาราง พร้อมข้อมูล User name, Role, จำนวนลูกค้าที่ดูแล (# Customers) และจำนวนผู้ใต้บังคับบัญชา (# Subordinates)</td>
</tr>
<tr>
<td>FR-RM-002</td>
<td>ระบบต้องมีช่องค้นหา (Search user) เพื่อกรองรายการ Responsibility ตามชื่อ user</td>
</tr>
<tr>
<td>FR-RM-003</td>
<td>ระบบต้องรองรับการสร้าง Responsibility ใหม่ผ่าน Form modal โดยกำหนดได้ 1 Responsibility ต่อ 1 user</td>
</tr>
<tr>
<td>FR-RM-004</td>
<td>ระบบต้องให้ผู้ใช้เลือก user (CS / Sales / Sales Manager) เป็นเจ้าของ Responsibility และแสดง role ของ user นั้น</td>
</tr>
<tr>
<td>FR-RM-005</td>
<td>ระบบต้องให้เพิ่ม/ลบลูกค้าที่ user ดูแลโดยตรง (customer_assignment) ได้</td>
</tr>
<tr>
<td>FR-RM-006</td>
<td>• ระบบต้องให้เพิ่ม/ลบผู้ใต้บังคับบัญชา (subordinates<br />
• staff_hierarchy) ของ user ได้</td>
</tr>
<tr>
<td>FR-RM-007</td>
<td>ระบบต้องคำนวณสิทธิ์การมองเห็นแบบ roll-up: user เห็นลูกค้าที่ดูแลโดยตรง ∪ ลูกค้าของ subordinate ทุกชั้นใต้ตน</td>
</tr>
<tr>
<td>FR-RM-008</td>
<td>ระบบต้องรองรับการแก้ไข (Edit) และลบ (Delete) Responsibility โดยมีการยืนยันก่อนลบ</td>
</tr>
<tr>
<td>FR-RM-009</td>
<td>ระบบต้องป้องกันการเกิดวงจร (loop) ใน hierarchy เมื่อเพิ่มผู้ใต้บังคับบัญชา และตรวจสอบก่อนบันทึก</td>
</tr>
<tr>
<td>FR-RM-010</td>
<td>ระบบต้องส่งข้อมูลสิทธิ์การมองเห็นให้หน้า Live Conversations (LC) ใช้กรองบทสนทนา</td>
</tr>
</tbody>
</table>

### 2.9.3 Business Rules

| **ID** | **Rule** |
|----|----|
| BR-RM-001 | หน่วยข้อมูล (unit) คือ Responsibility ต่อ 1 user โดย 1 user มีได้เพียง 1 Responsibility (ห้ามซ้ำ) |
| BR-RM-002 | สิทธิ์การมองเห็นบทสนทนาของ user = ลูกค้าที่ดูแลโดยตรง ∪ ลูกค้าของ subordinate ทุกชั้นใต้ตน (roll-up ขึ้นตามลำดับชั้น) |
| BR-RM-003 | manager ทุกชั้นเหนือขึ้นไปสามารถมองเห็นบทสนทนาของลูกค้าที่อยู่ใต้สายงานได้ เช่น Sales Manager เห็นลูกค้าของ Sales/CS ทุกคนใต้ตน |
| BR-RM-004 | RM ควบคุมเฉพาะการมองเห็น (visibility) เท่านั้น ไม่จำกัดการ claim — เมื่อมองเห็นบทสนทนาแล้วสามารถ claim ได้ |
| BR-RM-005 | ห้ามสร้างวงจร (loop) ใน hierarchy: ห้ามเลือกตัวเองเป็นผู้ใต้บังคับบัญชา และห้ามเลือก user ที่ทำให้เกิดวงจรในทุกชั้นของลำดับชั้น |
| BR-RM-006 | เมื่อลบ Responsibility ระบบต้องลบข้อมูล customer_assignment และ staff_hierarchy ของ user นั้นด้วย |
| BR-RM-007 | ในโหมด Edit ช่อง User จะถูกล็อก ไม่สามารถเปลี่ยนเจ้าของ Responsibility ได้ |
| BR-RM-008 | แหล่งข้อมูลตั้งต้นของ mapping ผู้ดูแล (SAP KNVV/CRM หรือ manual) ยังต้องยืนยัน (CHG-M01) |

### 2.9.4 Screen Specification

(รูปที่ n หน้าจัดการความรับผิดชอบ)

<img src="./.claude/skills/meowskills-docx/output/.media/media/image9.png" style="width:5.90551in;height:4.10105in" />

ตารางรายละเอียดของหน้าจอ

<table>
<colgroup>
<col style="width: 16%" />
<col style="width: 17%" />
<col style="width: 14%" />
<col style="width: 14%" />
<col style="width: 17%" />
<col style="width: 19%" />
</colgroup>
<thead>
<tr>
<th><strong>Field</strong></th>
<th><strong>Type</strong></th>
<th><strong>Required</strong></th>
<th><strong>Editable</strong></th>
<th><strong>Default</strong></th>
<th><strong>Description</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>Toolbar (List)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Search user</td>
<td>Textbox</td>
<td>N</td>
<td>Y</td>
<td>-</td>
<td>ช่องค้นหามุมซ้ายบนสำหรับกรองรายการตามชื่อ user (debounce)</td>
</tr>
<tr>
<td>New Responsibility</td>
<td>Button</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>ปุ่มมุมขวาบน (primary) เปิด Form modal โหมด create</td>
</tr>
<tr>
<td>List Columns</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>User name</td>
<td>Label/Avatar</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>ชื่อ user เจ้าของ Responsibility</td>
</tr>
<tr>
<td>Role</td>
<td>Badge</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>บทบาท CS / Sales / Sales Manager แสดงสีต่างกันตาม role</td>
</tr>
<tr>
<td># Customers</td>
<td>Number</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>จำนวนลูกค้าที่ดูแลโดยตรง (นับจาก customer_assignment)</td>
</tr>
<tr>
<td># Subordinates</td>
<td>Number</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>จำนวนผู้ใต้บังคับบัญชาโดยตรง (นับจาก staff_hierarchy)</td>
</tr>
<tr>
<td>Actions</td>
<td>IconButton</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>ปุ่ม Edit (เปิด Form modal) และ Delete (ยืนยันก่อนลบ)</td>
</tr>
<tr>
<td>Form Modal — User (RM-1)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>User</td>
<td>Dropdown/select</td>
<td>Y</td>
<td>Y</td>
<td>-</td>
<td>เลือก user เจ้าของ Responsibility (CS/Sales/Sales Manager) พร้อมแสดง role; 1 Responsibility ต่อ user; ล็อกในโหมด edit</td>
</tr>
<tr>
<td>Form Modal — Customers (RM-2)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Customers</td>
<td>Multiselect / add-list</td>
<td>N</td>
<td>Y</td>
<td>-</td>
<td>ลูกค้าที่ user ดูแลโดยตรง (customer_assignment) เพิ่ม/ลบได้; แสดงเป็น chip/แถว + ปุ่มเพิ่ม + ปุ่มลบต่อรายการ</td>
</tr>
<tr>
<td>Form Modal — Subordinates (RM-3)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Subordinates</td>
<td>Multiselect / add-list</td>
<td>N</td>
<td>Y</td>
<td>-</td>
<td>ผู้ใต้บังคับบัญชาของ user (staff_hierarchy) เพิ่ม/ลบได้; มี loop-prevention; แสดงเป็น chip/แถว + ปุ่มเพิ่ม + ปุ่มลบต่อรายการ</td>
</tr>
<tr>
<td>Form Modal — Actions</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Save</td>
<td>Button (primary)</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>• บันทึก Responsibility<br />
• เขียน customer_assignment + staff_hierarchy; เปิดใช้งานเมื่อเลือก User และผ่าน loop-prevention</td>
</tr>
<tr>
<td>Cancel</td>
<td>Button</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>ปิด modal โดยไม่บันทึก</td>
</tr>
</tbody>
</table>

### 2.9.5 Validation Rules

| **Field** | **Validation** | **Error Message** |
|----|----|----|
| User | ต้องเลือก user (required) | "กรุณาเลือก user เจ้าของ Responsibility" |
| User | 1 Responsibility ต่อ user (ห้ามซ้ำ) | "user นี้มี Responsibility อยู่แล้ว ไม่สามารถสร้างซ้ำได้" |
| Subordinates | ห้ามเลือกตัวเองเป็นผู้ใต้บังคับบัญชา | "ไม่สามารถเลือกตัวเองเป็นผู้ใต้บังคับบัญชาได้" |
| Subordinates | ห้ามสร้างวงจร (loop) ใน hierarchy ทุกชั้น | "การเลือกนี้ทำให้เกิดวงจรในลำดับชั้น กรุณาเลือกใหม่" |
| Customers | ลูกค้าที่เลือกต้องมีอยู่จริงในระบบ | "ไม่พบลูกค้าที่เลือก กรุณาตรวจสอบอีกครั้ง" |

### 2.9.6 Exception Handling

| **Scenario** | **System Response** |
|----|----|
| ไม่มี Responsibility ในระบบ | แสดงข้อความ "ยังไม่มี Responsibility — กด New Responsibility เพื่อเริ่ม" |
| กำลังโหลดข้อมูลรายการ | แสดง skeleton rows ระหว่างรอข้อมูล |
| โหลดข้อมูลล้มเหลว | แสดง inline error พร้อมปุ่ม Retry |
| ผู้ใช้กด Delete Responsibility | แสดง confirm dialog เพื่อยืนยันก่อนลบ; เมื่อยืนยันจึงลบ customer_assignment + staff_hierarchy ของ user นั้น |
| กด Save โดยยังไม่เลือก User หรือมี loop | ปิดการใช้งานปุ่ม Save และบล็อกการบันทึก พร้อมแสดงข้อความ validation |
| บันทึกข้อมูลไม่สำเร็จ (ระบบขัดข้อง) | แสดงข้อความแจ้งข้อผิดพลาดและคงข้อมูลในฟอร์มไว้ให้ผู้ใช้ลองบันทึกใหม่ |

## **2.10 \[Chatbot\] SLA Report**

### 2.10.1 Overview

หน้า SLA Report เป็นรายงานสำหรับวัดระยะเวลาการตอบสนองของเจ้าหน้าที่ต่อบทสนทนาที่ถูก escalate จากบอทไปยังคน โดยวัดผลเป็นข้อมูลอ้างอิง (measured) ไม่ได้บังคับหรือบล็อกการทำงาน (not enforced) รายงานคำนวณ First-response duration (ตั้งแต่สถานะ ESCALATED จนถึงข้อความแรกของเจ้าหน้าที่) และ Resolve duration (ตั้งแต่ ESCALATED จนกลับเป็น BOT) พร้อมเทียบกับเป้าหมาย SLA target ที่ตั้งค่าได้จาก AI Chat Settings (CS-4) ผู้ใช้สามารถกรองตามช่วงเวลา ผู้ดูแล และบริษัท และเลือกดูได้ทั้งแบบ Tree (roll-up ตามสายบังคับบัญชาใน RM) และแบบ Flat (รายบริษัท) หน้านี้เป็นรายงานอ่านอย่างเดียว แก้ไขได้เฉพาะตัวกรอง (Filters) เท่านั้น

### 2.10.2 Functional Requirement

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th><strong>ID</strong></th>
<th><strong>Requirement</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>FR-SR-001</td>
<td>ระบบต้องคำนวณและแสดง First-response duration ของบทสนทนาที่ถูก escalate โดยวัดจากเวลา escalated_at ถึง first_response_at</td>
</tr>
<tr>
<td>FR-SR-002</td>
<td>ระบบต้องคำนวณและแสดง Resolve duration โดยวัดจากเวลา escalated_at ถึง resolved_at (กลับเป็นสถานะ BOT)</td>
</tr>
<tr>
<td>FR-SR-003</td>
<td>ระบบต้องเทียบ First-response/Resolve กับ SLA target ที่ตั้งค่าได้จาก AI Chat Settings (CS-4) และไฮไลต์รายการที่เกินเป้า (วัดผลเท่านั้น ไม่บล็อกงาน)</td>
</tr>
<tr>
<td>FR-SR-004</td>
<td>ระบบต้องให้ผู้ใช้กรองรายงานตามช่วงเวลา (Date range), ผู้ดูแล (Owner), และบริษัท (Company) และ re-query รายงานเมื่อเปลี่ยนค่ากรอง</td>
</tr>
<tr>
<td>FR-SR-005</td>
<td>ระบบต้องรองรับการสลับมุมมองระหว่าง Tree (roll-up ตามสายบังคับบัญชา) และ Flat (รายบริษัท) โดยค่าเริ่มต้นเป็น Tree</td>
</tr>
<tr>
<td>FR-SR-006</td>
<td>• ระบบต้องแสดงรายงานแบบต้นไม้ (Hierarchy tree) ตามสาย staff_hierarchy ใน RM: manager<br />
• subordinates ทุกชั้น<br />
• บทสนทนา (leaf) พร้อม subtotal roll-up ในแต่ละโหนด</td>
</tr>
<tr>
<td>FR-SR-007</td>
<td>ระบบต้องแสดง Summary tiles สรุปค่า Avg first-response, Avg resolve, และ % over-target ตามผลของตัวกรองปัจจุบัน</td>
</tr>
<tr>
<td>FR-SR-008</td>
<td>ระบบต้องให้ผู้ใช้เจาะดูบทสนทนารายเคสได้จาก leaf ของ Tree view หรือคลิกที่แถวบริษัทใน Flat view</td>
</tr>
<tr>
<td>FR-SR-009</td>
<td>ระบบต้องจำกัดขอบเขตข้อมูลที่แสดงตามสิทธิ์การมองเห็น (visibility) ของผู้ใช้ตาม RM โดยเห็นได้เฉพาะ subordinate ใต้ตน</td>
</tr>
</tbody>
</table>

### 2.10.3 Business Rules

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th><strong>ID</strong></th>
<th><strong>Rule</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>BR-SR-001</td>
<td>First-response duration วัดจาก escalated_at ถึง first_response_at; Resolve duration วัดจาก escalated_at ถึง resolved_at</td>
</tr>
<tr>
<td>BR-SR-002</td>
<td>Duration นับเฉพาะเวลาทำการ (business-hours elapsed) เมื่อ businessHoursEnabled=on (CS-4): เวลานอกวัน/เวลาทำการ (workStartTime–workEndTime, workingDays, tz=timezone) และวันหยุด (holidays) ไม่นับเข้า duration — เช่น ลูกค้าถามตอนเย็น นาฬิกา SLA จะเริ่มนับเมื่อเปิดทำการวันถัดไป</td>
</tr>
<tr>
<td>BR-SR-003</td>
<td>• ถ้า businessHoursEnabled=off<br />
• นับแบบ 24/7 (raw elapsed)</td>
</tr>
<tr>
<td>BR-SR-004</td>
<td>หน่วยของ SLA target = นาทีของเวลาทำการ (working-time minutes) ไม่ใช่ wall-clock</td>
</tr>
<tr>
<td>BR-SR-005</td>
<td>timestamps (escalated_at / first_response_at / resolved_at) จัดเก็บเป็นเวลาดิบ (UTC); การปรับ business-hours คำนวณตอนสร้างรายงาน — เปลี่ยนเวลาทำการ (CS-4) แล้ว duration ถูก re-derive ให้สอดคล้องทั้งหมด</td>
</tr>
<tr>
<td>BR-SR-006</td>
<td>SLA เป็นการวัดผลเท่านั้น (measured, not enforced) — รายการที่เกินเป้าถูกไฮไลต์ (แดง/amber) แต่ไม่บล็อกงาน</td>
</tr>
<tr>
<td>BR-SR-007</td>
<td>Avg first-response คำนวณเฉพาะเคสที่มี first_response_at; Avg resolve คำนวณเฉพาะเคสที่มี resolved_at</td>
</tr>
<tr>
<td>BR-SR-008</td>
<td>% over-target = count(over-target) ÷ count(total) โดยเทียบกับ target จาก Settings CS-4</td>
</tr>
<tr>
<td>BR-SR-009</td>
<td>Tree roll-up (SR-5): ค่าของโหนด manager = aggregate ของบทสนทนาที่ตน + subordinate ทุกชั้นใต้ตนรับผิดชอบ (ไม่ใช่แค่ที่ตน claim เอง)</td>
</tr>
<tr>
<td>BR-SR-010</td>
<td>Roll-up คำนวณจากชุดบทสนทนาของทั้งกิ่ง (โหนด + subordinate ทุกชั้น) โดยไม่ pre-aggregate ต่อโหนดแล้วเฉลี่ยซ้ำ เพื่อกัน bias จากจำนวนเคสไม่เท่ากัน</td>
</tr>
<tr>
<td>BR-SR-011</td>
<td>โครง hierarchy ใช้สาย staff_hierarchy เดียวกับ RM visibility ซึ่งเป็น SSOT เดียว (ตั้งค่าที่หน้า Responsibility Management, RM)</td>
</tr>
<tr>
<td>BR-SR-012</td>
<td>SLA target เป็นค่าอ้างอิงอ่านอย่างเดียวในหน้านี้; แก้ไขได้ที่ AI Chat Settings (CS-4) เท่านั้น</td>
</tr>
</tbody>
</table>

### 2.10.4 Screen Specification

(รูปที่ n รายงาน SLA)

<img src="./.claude/skills/meowskills-docx/output/.media/media/image10.png" style="width:5.90551in;height:4.10105in" />

ตารางรายละเอียดของหน้าจอ

<table style="width:100%;">
<colgroup>
<col style="width: 15%" />
<col style="width: 17%" />
<col style="width: 13%" />
<col style="width: 12%" />
<col style="width: 18%" />
<col style="width: 22%" />
</colgroup>
<thead>
<tr>
<th><strong>Field</strong></th>
<th><strong>Type</strong></th>
<th><strong>Required</strong></th>
<th><strong>Editable</strong></th>
<th><strong>Default</strong></th>
<th><strong>Description</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>Filters (SR-4)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Date range</td>
<td>Date (range)</td>
<td>Y</td>
<td>Y</td>
<td>Last 30 days</td>
<td>ช่วงเวลาที่กรอง (from น้อยกว่าหรือเท่ากับ to) เช่น 30 วัน; กรองตาม conversations.escalated_at</td>
</tr>
<tr>
<td>Owner</td>
<td>Dropdown</td>
<td>N</td>
<td>Y</td>
<td>-</td>
<td>เลือกผู้ดูแล (CS/Sales/SM); ว่าง = ทุกผู้ดูแล</td>
</tr>
<tr>
<td>Company</td>
<td>Textbox (search)</td>
<td>N</td>
<td>Y</td>
<td>-</td>
<td>ค้นด้วย company id/name; ว่าง = ทุกบริษัท</td>
</tr>
<tr>
<td>SLA target (reference)</td>
<td>Label</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>แสดงเป้า first-response + resolve ที่ใช้เทียบ; อ่านอย่างเดียว ตั้งค่าที่ AI Chat Settings (CS-4)</td>
</tr>
<tr>
<td>View mode</td>
<td>Toggle/Segmented</td>
<td>Y</td>
<td>Y</td>
<td>Tree</td>
<td>สลับ Tree (roll-up ตามสายบังคับบัญชา) / Flat (รายบริษัท)</td>
</tr>
<tr>
<td>Root owner</td>
<td>Dropdown</td>
<td>N</td>
<td>Y</td>
<td>-</td>
<td>เลือกโหนดรากของ tree; ว่าง = ตัวผู้ใช้ปัจจุบัน; จำกัดเฉพาะ node ที่ผู้ใช้มีสิทธิ์เห็นตาม RM</td>
</tr>
<tr>
<td>Summary tiles (SR-1/SR-2/SR-3)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Avg first-response</td>
<td>Label (duration)</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>ค่าเฉลี่ยเวลาตอบครั้งแรก (business-hours) ตามผลกรอง เช่น "12m 30s"</td>
</tr>
<tr>
<td>Avg resolve</td>
<td>Label (duration)</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>ค่าเฉลี่ยเวลาปิดเคส (business-hours) ตามผลกรอง เช่น "1h 45m"</td>
</tr>
<tr>
<td>% over-target</td>
<td>Label (%) / Badge</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>สัดส่วนเคสที่เกินเป้า (over-target ÷ total); วัดผลเท่านั้น ไม่บล็อก</td>
</tr>
<tr>
<td>Tree/report — Hierarchy Roll-up (SR-5, default view)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Node (staff / conversation)</td>
<td>Tree cell (expand/collapse)</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>โหนดเจ้าหน้าที่ (RM) หรือบทสนทนา (leaf); เยื้องตามระดับชั้น; ราก = root owner</td>
</tr>
<tr>
<td>Role / Level</td>
<td>Label</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>บทบาทเจ้าหน้าที่ + ระดับใน hierarchy เช่น Sales Manager / Sales / CS</td>
</tr>
<tr>
<td>Escalated count</td>
<td>Number (roll-up)</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>จำนวนเคส escalate รวมทั้งกิ่ง (โหนด + ลูกหลาน)</td>
</tr>
<tr>
<td>Total first-response (mins)</td>
<td>Number (roll-up)</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>ผลรวมเวลาตอบครั้งแรก (นาที, business-hours) ของทั้งกิ่ง</td>
</tr>
<tr>
<td>Total resolve (mins)</td>
<td>Number (roll-up)</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>ผลรวมเวลาปิดเคส (นาที, business-hours) ของทั้งกิ่ง</td>
</tr>
<tr>
<td>Avg first-response</td>
<td>Label (duration, roll-up)</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>subtotal เวลาตอบครั้งแรกเฉลี่ยของสายงาน (business-hours)</td>
</tr>
<tr>
<td>Avg resolve</td>
<td>Label (duration, roll-up)</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>subtotal เวลาปิดเคสเฉลี่ยของสายงาน (business-hours)</td>
</tr>
<tr>
<td>% over-target</td>
<td>Label (%) / Badge (roll-up)</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>สัดส่วนเกินเป้าของทั้งกิ่ง; ไฮไลต์โหนดที่เกินเป้าเยอะ (วัดผล ไม่บล็อก)</td>
</tr>
<tr>
<td>List/report — Company SLA (Flat view, SR-1/SR-2/SR-3)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Company</td>
<td>Link</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>• ชื่อบริษัท + รหัสในฟิลด์เดียว; คลิก<br />
• เจาะดูบทสนทนาของบริษัท</td>
</tr>
<tr>
<td>Owner</td>
<td>Label</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>• ผู้ดูแลของบริษัท; หลายคน<br />
• แสดงรวม/หลัก</td>
</tr>
<tr>
<td>Escalated count</td>
<td>Number</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>จำนวนเคสของบริษัทในช่วงที่กรอง</td>
</tr>
<tr>
<td>Total first-response (mins)</td>
<td>Number</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>ผลรวมเวลาตอบครั้งแรก (นาที, business-hours)</td>
</tr>
<tr>
<td>Avg first-response</td>
<td>Label (duration)</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>ค่าเฉลี่ยเวลาตอบครั้งแรก; เฉพาะเคสที่มี first_response_at</td>
</tr>
<tr>
<td>Total resolve (mins)</td>
<td>Number</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>ผลรวมเวลาปิดเคส (นาที, business-hours)</td>
</tr>
<tr>
<td>Avg resolve</td>
<td>Label (duration)</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>ค่าเฉลี่ยเวลาปิดเคส; เฉพาะเคสที่มี resolved_at</td>
</tr>
<tr>
<td>% over-target</td>
<td>Label (%) / Badge</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>สัดส่วนเคสที่ first-response หรือ resolve เกินเป้า; ไฮไลต์แถว (วัดผล ไม่บล็อก)</td>
</tr>
</tbody>
</table>

### 2.10.5 Validation Rules

| **Field** | **Validation** | **Error Message** |
|----|----|----|
| Date range | ค่า from ต้องน้อยกว่าหรือเท่ากับ to (from น้อยกว่าหรือเท่ากับ to) | กรุณาเลือกช่วงเวลาที่ถูกต้อง (วันเริ่มต้องไม่เกินวันสิ้นสุด) |
| Root owner | ต้องเป็น node ที่ผู้ใช้มีสิทธิ์เห็นตาม RM | ไม่สามารถเลือกโหนดที่อยู่นอกขอบเขตสิทธิ์ของคุณ |

### 2.10.6 Exception Handling

| **Scenario** | **System Response** |
|----|----|
| ไม่มีบทสนทนา escalate ในช่วง/ผู้ดูแล/ลูกค้าที่กรอง | แสดงสถานะ Empty พร้อมข้อความ "ไม่มีข้อมูล SLA ในช่วงที่เลือก" |
| กำลังดึงข้อมูลรายงาน | แสดงโครง skeleton บน Summary tiles และตารางระหว่าง query |
| การดึงข้อมูลรายงานล้มเหลว | แสดงแถบ error พร้อมปุ่ม Retry และคงค่า Filters เดิมไว้ |
| SLA target ยังไม่ได้ตั้งค่าใน CS-4 | แสดง SLA target เป็นค่าว่าง/ไม่ระบุ และไม่คำนวณ % over-target จนกว่าจะตั้งค่า target |
| ผู้ใช้พยายามเข้าถึงโหนดนอกขอบเขตสิทธิ์ RM | ซ่อนสาขาที่ไม่มีสิทธิ์ออกจาก tree; แสดงเฉพาะ subordinate ใต้ตน |

# **Churn Analysis Functional Specification**

## **3.1 \[Churn\] Dashboard**

### 3.1.1 Overview

หน้า Churn Analysis Dashboard เป็นหน้าจอสรุปภาพรวมความเสี่ยงการเลิกใช้งาน (churn) ของลูกค้า ประกอบด้วย KPI strip, การ์ดลูกค้าที่ต้องดำเนินการ (Likely Churn Customers) และตารางลูกค้าเสี่ยง churn หน้านี้เป็นแบบ READ-ONLY + INTERACTIVE NAVIGATION เท่านั้น ไม่มีการแก้ไข บันทึก filter หรือ modal ใด ๆ บนหน้านี้ การคลิกทุกจุด (KPI, การ์ด, แถวในตาราง) เป็นการนำทางไปยังหน้า Churn Action (CA) ซึ่งเป็น SSOT สำหรับ filter, detail และการแก้ไข (Acknowledge/Override/Action) โดยข้อมูล Churn Score/Tier มาจากโมเดล XGBoost และ Churn Type/Recommended Action มาจาก rule engine

### 3.1.2 Functional Requirement

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th><strong>ID</strong></th>
<th><strong>Requirement</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>FR-CD-001</td>
<td>ระบบต้องแสดง KPI strip แบบ read-only จำนวน 5 การ์ด ได้แก่ Total Customers, จำนวนลูกค้าต่อ tier (High/Medium/Low) และ Churn Rate โดยคำนวณจากข้อมูล prediction ทั้งหมด</td>
</tr>
<tr>
<td>FR-CD-002</td>
<td>• ระบบต้องให้ผู้ใช้คลิกการ์ด KPI แต่ละใบเพื่อกระโดดไปหน้า Churn Action (CA) พร้อมตั้ง filter ให้ตรงกับการ์ดที่คลิก (Total<br />
• All, การ์ด tier<br />
• Risk Tier=&lt;tier&gt;, Churn Rate<br />
• Risk Tier=High)</td>
</tr>
<tr>
<td>FR-CD-003</td>
<td>• ระบบต้องแสดงจำนวนการ์ด tier ให้สอดคล้องกับจำนวน threshold ที่ตั้งใน Churn Settings (CB) โดยจำนวน tier = จำนวน threshold + 1 (ปัจจุบัน 2 threshold<br />
• 3 tier)</td>
</tr>
<tr>
<td>FR-CD-004</td>
<td>ระบบต้องแสดงตารางลูกค้าเสี่ยง churn (Customer Risk Table) แบบ read-only ประกอบด้วยคอลัมน์ Customer (+ป้าย Credit Alert), Tier badge, Churn Score (0–100) และ Churn Type (+ไอคอน Wand เมื่อมี override)</td>
</tr>
<tr>
<td>FR-CD-005</td>
<td>• ระบบต้องเรียงลำดับตารางและการ์ดแบบตายตัวตาม effective_tier (High<br />
• Medium<br />
• Low) แล้วตาม churn_score จากมากไปน้อย โดยไม่มี sort control หรือ filter control บนหน้านี้</td>
</tr>
<tr>
<td>FR-CD-006</td>
<td>ระบบต้องให้ผู้ใช้คลิกแถวในตารางเพื่อกระโดดไปหน้า Churn Action (CA) แล้วเปิด form ของลูกค้ารายนั้น (transaction-level navigation) โดยไม่มี modal แก้ไขบน dashboard</td>
</tr>
<tr>
<td>FR-CD-007</td>
<td>ระบบต้องแสดงส่วน Likely Churn Customers (Action Needed) เป็นการ์ดของลูกค้าที่ต้องดำเนินการ (High tier ∪ credit-limit alert) พร้อมรายละเอียด tier/score/type/risk factors/credit alert/ack status/recommended action</td>
</tr>
<tr>
<td>FR-CD-008</td>
<td>ระบบต้องให้ผู้ใช้คลิกการ์ด Likely Churn หรือปุ่ม "View all" เพื่อนำทางไปหน้า Churn Action (CA) โดยการ์ดคลิกจะเปิด form ของลูกค้ารายนั้น</td>
</tr>
<tr>
<td>FR-CD-009</td>
<td>ระบบต้องแสดงข้อมูลทั้งหมดตามขอบเขตสิทธิ์ของผู้ดูแล (My customers) ผู้ใช้เห็นเฉพาะลูกค้าที่ตนรับผิดชอบ</td>
</tr>
<tr>
<td>FR-CD-010</td>
<td>ระบบต้องแปลงค่า churn_score จากช่วง 0–1 เป็น 0–100 เพื่อแสดงผล และแสดงป้าย ⚠ Credit Alert เมื่อ credit_alert_flag = true เท่านั้น</td>
</tr>
</tbody>
</table>

### 3.1.3 Business Rules

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th><strong>ID</strong></th>
<th><strong>Rule</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>BR-CD-001</td>
<td>หน้า Dashboard เป็น READ-ONLY + NAVIGATION เท่านั้น ไม่ใช่ SSOT — ทุก field มี Editable = N และไม่มี form/modal/filter บนหน้านี้</td>
</tr>
<tr>
<td>BR-CD-002</td>
<td>Churn Action (CA) เป็น SSOT สำหรับ filter, detail และการแก้ไขทั้งหมด (Acknowledge/Override/Action) การคลิกทุกจุดบน dashboard เป็นการนำทางไป CA</td>
</tr>
<tr>
<td>BR-CD-003</td>
<td>การจัดกลุ่ม tier อ้างอิง threshold ที่ตั้งใน Churn Settings (CB): จำนวน tier = จำนวน threshold + 1; ค่าปัจจุบัน tier_high = 0.6 และ tier_low แบ่งเป็น High / Medium / Low</td>
</tr>
<tr>
<td>BR-CD-004</td>
<td>ลูกค้าจัดเป็น High tier เมื่อ churn_score มากกว่าหรือเท่ากับ tier_high (0.6); Medium เมื่ออยู่ระหว่าง tier_low และ tier_high; Low เมื่อ น้อยกว่า tier_low</td>
</tr>
<tr>
<td>BR-CD-005</td>
<td>Churn Rate นับเฉพาะ tier สูงสุด (%High = High / Total) โดยนิยาม High-only เทียบกับ High+Medium ยังต้องยืนยัน (CHG-U07)</td>
</tr>
<tr>
<td>BR-CD-006</td>
<td>Credit Alert แสดงเมื่อยอดใช้เครดิตถึงเกณฑ์ credit_alert_pct (ค่า default 80%) ทำให้ credit_alert_flag = true</td>
</tr>
<tr>
<td>BR-CD-007</td>
<td>ชุด Likely Churn Customers ใช้ flagged inbox ชุดเดียวกับ CA (High tier ∪ credit-limit alert) แสดงแบบ read-only บน dashboard</td>
</tr>
<tr>
<td>BR-CD-008</td>
<td>• การเรียงลำดับตารางและการ์ดตายตัว: effective_tier (High<br />
• Medium<br />
• Low) แล้วตาม churn_score มาก<br />
• น้อย โดยรายการ Pending (ยังไม่ ack) มาก่อน (ยืนยันเกณฑ์กับ business)</td>
</tr>
<tr>
<td>BR-CD-009</td>
<td>Churn Score/Tier มาจากโมเดล XGBoost ส่วน Churn Type/Recommended Action มาจาก rule engine (Type Classification Rules)</td>
</tr>
<tr>
<td>BR-CD-010</td>
<td>ไอคอน Wand แสดงบน Churn Type เมื่อ override_tier ไม่เท่ากับ null เพื่อบ่งชี้ว่ามีการ override tier จากค่าเดิม</td>
</tr>
<tr>
<td>BR-CD-011</td>
<td>ขอบเขตข้อมูลจำกัดตามสิทธิ์ผู้ดูแล (My customers) เช่นเดียวกับ CA</td>
</tr>
</tbody>
</table>

### 3.1.4 Screen Specification

(รูปที่ n แดชบอร์ดวิเคราะห์การเลิกใช้งาน)

<img src="./.claude/skills/meowskills-docx/output/.media/media/image11.png" style="width:5.90551in;height:4.10105in" />

ตารางรายละเอียดของหน้าจอ

<table style="width:100%;">
<colgroup>
<col style="width: 13%" />
<col style="width: 11%" />
<col style="width: 9%" />
<col style="width: 8%" />
<col style="width: 16%" />
<col style="width: 40%" />
</colgroup>
<thead>
<tr>
<th><strong>Field</strong></th>
<th><strong>Type</strong></th>
<th><strong>Required</strong></th>
<th><strong>Editable</strong></th>
<th><strong>Default</strong></th>
<th><strong>Description</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>KPI Strip (CD-1)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Total Customers</td>
<td>Number</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>• จำนวนลูกค้าทั้งหมดจาก count(predictions); คลิก<br />
• CA (filter: All)</td>
</tr>
<tr>
<td>Per-tier count</td>
<td>Number</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>• จำนวนลูกค้าต่อ tier ที่ threshold นิยาม (ปัจจุบัน 3 การ์ด: High=แดง/Medium=เหลือง/Low=เขียว); คลิก<br />
• CA (filter: Risk Tier=&lt;tier&gt;)</td>
</tr>
<tr>
<td>Churn Rate</td>
<td>Number(%)</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>• อัตรา %High = High / Total (นับเฉพาะ tier สูงสุด); คลิก<br />
• CA (filter: Risk Tier=High)</td>
</tr>
<tr>
<td>Likely Churn Customers — Section Header (CD-8)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Title + count</td>
<td>Label + Badge</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>หัวข้อพร้อมจำนวนจาก flagged inbox ของ CA เช่น "Likely to Churn — Action Needed (n)"</td>
</tr>
<tr>
<td>• View all<br />
• CA</td>
<td>Link/Button</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>• ปุ่ม CTA มุมขวา; คลิก<br />
• นำทางไปหน้า Churn Action (inbox)</td>
</tr>
<tr>
<td>Likely Churn — Customer Card (repeat, top-N) (CD-8)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Customer</td>
<td>Label</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>ชื่อลูกค้า + รหัส (CUST-nnnn)</td>
</tr>
<tr>
<td>Tier</td>
<td>Badge</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>High(แดง)/Medium(เหลือง)/Low(เขียว); แสดง wand เมื่อ override</td>
</tr>
<tr>
<td>Churn Score</td>
<td>Number(0–100)</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>churn_score ×100</td>
</tr>
<tr>
<td>Churn Type</td>
<td>Chip</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>Financial/Price/Disengagement/Loyalty/None/Other</td>
</tr>
<tr>
<td>Top risk factors</td>
<td>Chips</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>ปัจจัยเสี่ยง top-2/3 แสดงเป็นชิปเล็ก</td>
</tr>
<tr>
<td>Credit Alert</td>
<td>Badge</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>⚠ Credit Alert เมื่อ credit_alert_flag = true (ซ่อนเมื่อ false)</td>
</tr>
<tr>
<td>Ack status</td>
<td>Badge</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>Acknowledged (+ผู้/เวลา) หรือ Pending — เตือนงานที่ยังไม่รับทราบ</td>
</tr>
<tr>
<td>Recommended action</td>
<td>Label</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>คำแนะนำสั้น ๆ ต่อการ์ด (จาก rule engine)</td>
</tr>
<tr>
<td>• Card action<br />
• CA</td>
<td>Button/Click</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>• คลิกการ์ด<br />
• เปิดลูกค้ารายนั้นในหน้า Churn Action</td>
</tr>
<tr>
<td>Customer Risk Table (CD-3)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Customer</td>
<td>Label + Badge</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>ชื่อ + รหัส (CUST-nnnn); ป้าย ⚠ Credit Alert เมื่อ credit_alert_flag = true</td>
</tr>
<tr>
<td>Tier</td>
<td>Badge</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>badge วงกลม High=แดง/Medium=เหลือง/Low=เขียว</td>
</tr>
<tr>
<td>Churn Score</td>
<td>Number(0–100)</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>• แปลง churn_score 0–1<br />
• 0–100</td>
</tr>
<tr>
<td>Churn Type</td>
<td>Label + Icon</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>• ข้อความ type + ไอคอน Wand เมื่อ override_tier ไม่เท่ากับ null; คลิกแถว<br />
• CA เปิด form</td>
</tr>
</tbody>
</table>

### 3.1.5 Validation Rules

| **Field** | **Validation** | **Error Message** |
|-----------|----------------|-------------------|
| \-        | \-             | \-                |

### 3.1.6 Exception Handling

| **Scenario** | **System Response** |
|----|----|
| ไม่มีข้อมูลลูกค้าในช่วงเวลา/เงื่อนไข (empty) | ตารางแสดง "ไม่พบลูกค้าตามเงื่อนไข"; ส่วน Likely Churn แสดง "ไม่มีลูกค้าที่ต้องดำเนินการ" (ซ่อน/ยุบการ์ด); KPI แสดงค่า 0 |
| กำลังโหลดข้อมูล (loading) | แสดง skeleton rows ในตารางและ placeholder ใน KPI/การ์ดจนกว่าข้อมูลจะพร้อม |
| การดึงข้อมูลล้มเหลว (churnFetch error) | แสดงข้อความแจ้งข้อผิดพลาดพร้อมปุ่ม Retry เพื่อเรียกข้อมูลใหม่ |
| การคำนวณ Churn Score/Tier ล้มเหลว (score computation failure) | ซ่อน/ข้ามรายการที่คำนวณไม่สำเร็จ พร้อมแสดงข้อความแจ้งเตือนว่าบางรายการไม่สามารถประเมินได้ และให้ผู้ใช้ลองใหม่ |
| ข้อมูลไม่เป็นปัจจุบัน (stale data) | แสดงป้าย/ข้อความระบุเวลาปรับปรุงข้อมูลล่าสุด เพื่อให้ผู้ใช้ทราบว่าข้อมูลอาจไม่ใช่ค่าล่าสุด |

## **3.2 \[Churn\] Churn Action**

### 3.2.1 Overview

หน้า Churn Action เป็นหน้ารวมการลงมือทำต่อลูกค้าที่ถูก flag ความเสี่ยง (churn เข้าสู่ High tier และ credit-limit alert) สำหรับทีม Sales/CS ที่รับผิดชอบ โดยแสดงเป็น inbox รายชื่อลูกค้าพร้อม filters และคอลัมน์สรุปความเสี่ยง เมื่อเปิดลูกค้าหนึ่งราย ผู้ใช้สามารถดำเนินการได้ครบในที่เดียว ทั้งดูรายละเอียด prediction/risk (read-only), Acknowledge รับทราบความเสี่ยง, Override ระดับความเสี่ยงพร้อมเหตุผล และบันทึก action/ผลลัพธ์จริง (HITL) หน้านี้เป็นการยุบรวมหน้า My Tasks และ Churn Feedback เดิมเข้าด้วยกัน และเป็นแหล่งข้อมูล (SOT) ให้การ์ด "Likely Churn Customers" บน Dashboard ข้อมูลจากบริการ Churn ดึงผ่าน CHURN_SERVICE_URL

### 3.2.2 Functional Requirement

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th><strong>ID</strong></th>
<th><strong>Requirement</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>FR-CA-001</td>
<td>• ระบบต้องแสดง inbox รายชื่อลูกค้าที่ถูก flag (churn เข้าสู่ High tier + credit-limit alert) เฉพาะลูกค้าที่ผู้ใช้รับผิดชอบ พร้อมคอลัมน์ Tier, Churn Score, Churn Type, Risk Factors, Credit Alert, Task Type และ Ack Status โดยเรียงตาม effective_tier (High<br />
• Medium<br />
• Low) แล้วตาม churn_score จากมากไปน้อย</td>
</tr>
<tr>
<td>FR-CA-002</td>
<td>ระบบต้องมี filters สำหรับกรองรายการ ได้แก่ My customers, Task type (All/Churn/Credit), Risk Tier และ Churn Type</td>
</tr>
<tr>
<td>FR-CA-003</td>
<td>ระบบต้องให้ผู้ใช้ Acknowledge รับทราบความเสี่ยงของลูกค้าแต่ละราย และบันทึก log churn_task_ack (customer_id, task_type, acknowledged_by, acknowledged_at)</td>
</tr>
<tr>
<td>FR-CA-004</td>
<td>ระบบต้องให้ผู้ใช้ Override ระดับความเสี่ยง (—/Low/Medium/High) พร้อมระบุเหตุผล และบันทึก churn_tier_override เพื่อปรับ effective_tier และป้อนกลับเข้าสู่การปรับน้ำหนักโมเดล (weight optimization) โดย sync กับหน้า Dashboard</td>
</tr>
<tr>
<td>FR-CA-005</td>
<td>ระบบต้องให้ผู้ใช้บันทึก Action &amp; Outcome (HITL) ต่อลูกค้าแต่ละราย ได้แก่ Actual Outcome, Risk Level Correct?, Actual Reason, Action Taken และ Action Result</td>
</tr>
<tr>
<td>FR-CA-006</td>
<td>ระบบต้องแสดงรายละเอียด Prediction &amp; Risk (read-only) ได้แก่ Prediction Details (effective_tier, churn_score), Risk Factors table และ Recommended Action เพื่อเป็น context ก่อนตัดสินใจ</td>
</tr>
</tbody>
</table>

### 3.2.3 Business Rules

| **ID** | **Rule** |
|----|----|
| BR-CA-001 | Trigger churn เกิดขึ้นเมื่อ churn_score ข้ามเกณฑ์ tier_high (0.6) เข้าสู่ High tier |
| BR-CA-002 | Trigger credit alert เกิดขึ้นเมื่อ credit_used_pct มากกว่าหรือเท่ากับ credit_alert_pct (ค่า default 80%) |
| BR-CA-003 | effective_tier = override_tier ?? risk_tier กล่าวคือใช้ override_tier เมื่อมีการ override มิฉะนั้นใช้ risk_tier จากโมเดล |
| BR-CA-004 | เมื่อเลือก Override tier เป็น "—" ให้ล้างค่า override_tier และกลับไปใช้ risk_tier |
| BR-CA-005 | Action Result จะ enabled เฉพาะเมื่อ Action Taken ไม่เท่ากับ none หากเลือก none ให้ disabled และล้างค่า Action Result |
| BR-CA-006 | ตัวเลือก Actual Reason ที่ตรงกับที่โมเดลทำนายจะต่อท้ายด้วย "(predicted)" |
| BR-CA-007 | Override ใช้กลไก churn_tier_override เดียวกับหน้า Dashboard (CD) จึง sync ทั้งสองหน้า |
| BR-CA-008 | Risk Factors table ใช้ getCriteriaList เป็นหลัก หากไม่มีให้ fallback เป็น top_risk_factors\[\] แสดงเป็น "Model Influence" จากค่า SHAP |

### 3.2.4 Screen Specification

(รูปที่ n หน้าดำเนินการต่อลูกค้าเสี่ยง — มุมมองรายการ (บน) และมุมมองฟอร์มดำเนินการ (ล่าง))

<img src="./.claude/skills/meowskills-docx/output/.media/media/image12.png" style="width:5.90551in;height:4.10105in" />

<img src="./.claude/skills/meowskills-docx/output/.media/media/image13.png" style="width:4.79528in;height:8.65814in" />

ตารางรายละเอียดของหน้าจอ

<table>
<colgroup>
<col style="width: 13%" />
<col style="width: 14%" />
<col style="width: 9%" />
<col style="width: 8%" />
<col style="width: 13%" />
<col style="width: 40%" />
</colgroup>
<thead>
<tr>
<th><strong>Field</strong></th>
<th><strong>Type</strong></th>
<th><strong>Required</strong></th>
<th><strong>Editable</strong></th>
<th><strong>Default</strong></th>
<th><strong>Description</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>Flagged Inbox — Filters (CA-1)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>My customers</td>
<td>Toggle</td>
<td>N</td>
<td>Y</td>
<td>on</td>
<td>สลับแสดงเฉพาะลูกค้าที่ผู้ใช้รับผิดชอบ ผูกกับ Responsibility (owner + subordinates)</td>
</tr>
<tr>
<td>Task type</td>
<td>Dropdown</td>
<td>N</td>
<td>Y</td>
<td>-</td>
<td>กรองตามแหล่งที่ flag: All / Churn / Credit</td>
</tr>
<tr>
<td>Risk Tier</td>
<td>Dropdown</td>
<td>N</td>
<td>Y</td>
<td>At Risk (High/Medium)</td>
<td>กรองบน effective_tier (All/High/Medium/Low)</td>
</tr>
<tr>
<td>Churn Type</td>
<td>Dropdown</td>
<td>N</td>
<td>Y</td>
<td>-</td>
<td>กรองบน churn_type ตัวเลือกสร้างจากชนิดที่พบ รวม "None"/"Other"</td>
</tr>
<tr>
<td>Flagged Inbox — Columns (CA-1)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Customer</td>
<td>Label</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>ชื่อลูกค้า + รหัส (CUST-nnnn) แสดงสองบรรทัด</td>
</tr>
<tr>
<td>Tier</td>
<td>Badge</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>badge วงกลม High(แดง)/Medium(เหลือง)/Low(เขียว) ตาม effective_tier มีไอคอน wand เมื่อมี override</td>
</tr>
<tr>
<td>Churn Score</td>
<td>Number</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>คะแนน 0–100 (แปลงจาก 0–1)</td>
</tr>
<tr>
<td>Churn Type</td>
<td>Chip/Tag</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>Financial/Price/Disengagement/Loyalty/None/Other</td>
</tr>
<tr>
<td>Risk Factors</td>
<td>Chip/Tag</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>top-2/3 factor (rank+feature) แสดงเป็นชิปเล็ก</td>
</tr>
<tr>
<td>Credit Alert</td>
<td>Badge</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>แสดง "⚠ Credit Alert" เมื่อ credit_used_pct มากกว่าหรือเท่ากับ credit_alert_pct ซ่อนเมื่อ false</td>
</tr>
<tr>
<td>Task Type</td>
<td>Badge</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>churn / credit</td>
</tr>
<tr>
<td>Ack Status</td>
<td>Badge</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>Acknowledged (พร้อมผู้/เวลา) หรือ Pending</td>
</tr>
<tr>
<td>Prediction Details (CA-5, read-only)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Customer</td>
<td>Label</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>ชื่อ + รหัสลูกค้า แสดงบนหัว form</td>
</tr>
<tr>
<td>Effective Tier</td>
<td>Badge</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>badge สีตาม tier มีไอคอน wand เมื่อ override</td>
</tr>
<tr>
<td>Churn Score</td>
<td>Number(0–100)</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>churn_score ×100 อ่านอย่างเดียว</td>
</tr>
<tr>
<td>Risk Factors Table (CA-5, read-only)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Factor</td>
<td>Label</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>ชื่อปัจจัย (fallback top_risk_factors.feature)</td>
</tr>
<tr>
<td>Trigger Criteria</td>
<td>Label</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>เกณฑ์ที่ทำให้ trigger (fallback = "Model Influence" จาก SHAP)</td>
</tr>
<tr>
<td>Actual Value</td>
<td>Label</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>ค่าจริงของลูกค้า (fallback top_risk_factors.value)</td>
</tr>
<tr>
<td>Recommended Action (CA-5, read-only)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Recommended Action</td>
<td>Label/Markdown</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>ข้อความคำแนะนำจาก rule engine ตาม churn_type อ่านอย่างเดียว</td>
</tr>
<tr>
<td>Acknowledge (CA-2)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Acknowledge</td>
<td>Button</td>
<td>Y</td>
<td>Y</td>
<td>-</td>
<td>กดเพื่อ log churn_task_ack เปลี่ยนเป็น "Acknowledged" และ disabled หลังกด</td>
</tr>
<tr>
<td>Ack state</td>
<td>Badge/Label</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>แสดง "Acknowledged by [ผู้] at [เวลา]" หรือ "Pending"</td>
</tr>
<tr>
<td>Override Tier (CA-3)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Override tier</td>
<td>Dropdown</td>
<td>N</td>
<td>Y</td>
<td>-</td>
<td>—/Low/Medium/High; "—" = ล้าง override เมื่อเลือกจะเปลี่ยน override_tier และ effective_tier</td>
</tr>
<tr>
<td>Reason</td>
<td>Textarea</td>
<td>N</td>
<td>Y</td>
<td>-</td>
<td>เหตุผลของการ override (free text)</td>
</tr>
<tr>
<td>Save</td>
<td>Button</td>
<td>Y</td>
<td>Y</td>
<td>-</td>
<td>• บันทึก churn_tier_override (tier + reason + ผู้ทำ + เวลา)<br />
• weight optimization และ sync กับ Dashboard</td>
</tr>
<tr>
<td>Clear</td>
<td>Button</td>
<td>N</td>
<td>Y</td>
<td>-</td>
<td>ล้าง override_tier กลับไปใช้ risk_tier</td>
</tr>
<tr>
<td>Action &amp; Outcome (CA-4, HITL)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Actual Outcome</td>
<td>Radio</td>
<td>Y</td>
<td>Y</td>
<td>-</td>
<td>churned / retained / too_early บังคับเลือกก่อน Submit</td>
</tr>
<tr>
<td>Risk Level Correct?</td>
<td>Radio</td>
<td>N</td>
<td>Y</td>
<td>-</td>
<td>yes / no โมเดลทำนายถูกหรือไม่</td>
</tr>
<tr>
<td>Actual Reason</td>
<td>Dropdown</td>
<td>N</td>
<td>Y</td>
<td>-</td>
<td>Financial / Engagement / Service / None ตัวที่โมเดลทายต่อท้าย "(predicted)"</td>
</tr>
<tr>
<td>Action Taken</td>
<td>Dropdown</td>
<td>N</td>
<td>Y</td>
<td>-</td>
<td>call / email / credit_review / none</td>
</tr>
<tr>
<td>Action Result</td>
<td>Dropdown</td>
<td>N</td>
<td>Y</td>
<td>-</td>
<td>successful / no_response / failed; enabled เมื่อ Action Taken ไม่เท่ากับ none</td>
</tr>
<tr>
<td>Submit</td>
<td>Button</td>
<td>Y</td>
<td>Y</td>
<td>-</td>
<td>POST feedback (action/outcome) ต้องเลือก Actual Outcome ก่อน</td>
</tr>
</tbody>
</table>

### 3.2.5 Validation Rules

| **Field** | **Validation** | **Error Message** |
|----|----|----|
| Actual Outcome | ต้องเลือกค่า (churned/retained/too_early) ก่อนกด Submit | "กรุณาเลือก Actual Outcome ก่อนบันทึก" |
| Action Result | เลือกได้เฉพาะเมื่อ Action Taken ไม่เท่ากับ none หากเปลี่ยน Action Taken เป็น none ต้องล้างค่าและ disabled | "Action Result ใช้ได้เมื่อมีการเลือก Action Taken เท่านั้น" |
| Reason (Override) | ควรระบุเหตุผลเมื่อทำการ Override tier ก่อนกด Save | "กรุณาระบุเหตุผลของการ Override ระดับความเสี่ยง" |
| Override tier | ต้องเลือกค่าใน —/Low/Medium/High ก่อนกด Save | "กรุณาเลือกระดับความเสี่ยงที่ต้องการ Override" |

### 3.2.6 Exception Handling

| **Scenario** | **System Response** |
|----|----|
| บริการ Churn ไม่พร้อมใช้งาน / เรียก CHURN_SERVICE_URL ล้มเหลว | แสดงข้อความ error พร้อมปุ่ม Retry และไม่แสดงข้อมูลลูกค้าที่ไม่สมบูรณ์ |
| ไม่มีลูกค้าที่ถูก flag ในความรับผิดชอบ | แสดงสถานะ Empty: "ไม่มีลูกค้าที่ถูก flag ในความรับผิดชอบของคุณ" |
| การคำนวณ score / prediction ล้มเหลว | แสดงข้อความแจ้งว่าไม่สามารถคำนวณคะแนนความเสี่ยงได้ และซ่อนส่วน Prediction/Risk detail พร้อมให้ Retry |
| บันทึก Override ล้มเหลว | แสดงข้อความว่าบันทึก Override ไม่สำเร็จ คงค่าเดิมไว้ ไม่ sync ไป Dashboard และให้ผู้ใช้ลองใหม่ |
| บันทึก Action/Outcome (feedback) ล้มเหลว | แสดงข้อความว่าบันทึกผลไม่สำเร็จ คงค่าที่กรอกไว้ในฟอร์ม และให้กด Submit ใหม่ |
| ระหว่างโหลดข้อมูล inbox | แสดง skeleton rows (Loading state) จนกว่าข้อมูลจะพร้อม |

## **3.3 \[Churn\] Churn Settings (Churn Board)**

### 3.3.1 Overview

หน้า Churn Settings (Churn Board) เป็นหน้าตั้งค่าโมเดลและกติกาการวิเคราะห์การเลิกใช้บริการ (churn) สำหรับผู้ดูแลระบบฝั่ง Back Office ครอบคลุมการกำหนด threshold ของการจัดระดับความเสี่ยง เกณฑ์การแจ้งเตือนวงเงินเครดิต การตั้งค่ารอบ retrain โมเดล และกฎการจำแนกประเภท churn (churn type) พร้อม Recommended Action การให้คะแนนความเสี่ยง (scoring) ใช้โมเดล XGBoost ส่วนการจำแนกประเภทและ action ใช้ rule engine ที่แยกจากโมเดล หน้านี้ยังแสดงสุขภาพของโมเดล (Model Health) และให้ผู้ดูแลสั่งเทรนใหม่ทันที (Force Train) ได้ โดยการเทรนจริงทำผ่าน Churn Service ที่ปลายทาง CHURN_SERVICE_URL

### 3.3.2 Functional Requirement

| **ID** | **Requirement** |
|----|----|
| FR-CB-001 | ระบบต้องให้ผู้ดูแลกำหนด tier threshold ได้ 2 ค่า คือ tier_high และ tier_low โดย churn_score ที่ มากกว่าหรือเท่ากับ tier_high จัดเป็น High (ถือเป็น churn alert), มากกว่าหรือเท่ากับ tier_low จัดเป็น Medium และต่ำกว่านั้นเป็น Low |
| FR-CB-002 | ระบบต้องให้ผู้ดูแลกำหนด credit-limit alert percentage (credit_alert_pct) เพื่อใช้เป็นกติกา deterministic: เมื่อ credit_used_pct มากกว่าหรือเท่ากับ ค่านี้ ให้เกิด credit alert โดยไม่ขึ้นกับโมเดล |
| FR-CB-003 | ระบบต้องให้ผู้ดูแลกำหนดเกณฑ์ drift / min-AUC (min_auc) เพื่อใช้เป็นเกณฑ์ตัดสินการ retrain อัตโนมัติเมื่อค่า AUC ของโมเดลต่ำกว่าเกณฑ์ |
| FR-CB-004 | ระบบต้องให้ผู้ดูแลตั้งค่ารอบ retrain อัตโนมัติได้ ประกอบด้วย retrain_scheduled (เปิด/ปิด), retrain_drift (เปิด/ปิด), retrain_cron_months และ retrain_cron_time โดย UI ทำหน้าที่บันทึกค่า schedule เท่านั้น การรันตามรอบเป็นหน้าที่ของ Cron / Scheduler service ฝั่ง churn |
| FR-CB-005 | ระบบต้องมีปุ่ม Force Train เพื่อสั่งเทรนโมเดล XGBoost ใหม่ทันที (manual) ผ่าน CHURN_SERVICE_URL (/api/churn/train) และแสดงผลความคืบหน้าหลังกด |
| FR-CB-006 | ระบบต้องให้ผู้ดูแลเพิ่ม แก้ไข และลบกฎการจำแนกประเภท churn (Type Classification Rules) ได้ โดยแต่ละกฎประกอบด้วยเงื่อนไข (parameter + operator + value) เชื่อมด้วย IF/OR และกำหนด Recommended Action |
| FR-CB-007 | เมื่อบันทึกกฎ ระบบต้อง re-evaluate ค่า churn_type และ recommended action ของลูกค้าทุกรายตามกฎล่าสุด |
| FR-CB-008 | ระบบต้องแสดง Model Health แบบ read-only ได้แก่ Status (Ready / Not Ready / Retraining), Last trained และ metrics (AUC, Precision, Recall, F1) ของโมเดล XGBoost |
| FR-CB-009 | ระบบต้องแสดง Feature Mapping Reference แบบ read-only ที่แม็ป feature กับแหล่งข้อมูล SAP/CRM เพื่อใช้อ้างอิง |

### 3.3.3 Business Rules

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th><strong>ID</strong></th>
<th><strong>Rule</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>BR-CB-001</td>
<td>• ค่า default ของ tier_high = 0.6 และ tier_low = 0.3; churn_score มากกว่าหรือเท่ากับ tier_high<br />
• High, มากกว่าหรือเท่ากับ tier_low<br />
• Medium, ต่ำกว่า<br />
• Low</td>
</tr>
<tr>
<td>BR-CB-002</td>
<td>การข้าม tier_high เข้า High ถือเป็น churn alert ในตัว ไม่มี score-alert แยกต่างหาก</td>
</tr>
<tr>
<td>BR-CB-003</td>
<td>• ค่า default ของ credit_alert_pct = 80 (%) เป็นกติกา deterministic: credit_used_pct มากกว่าหรือเท่ากับ ค่านี้<br />
• credit alert โดยไม่ขึ้นกับโมเดล</td>
</tr>
<tr>
<td>BR-CB-004</td>
<td>• ค่า default ของ drift / min-AUC = 0.65 เป็นเกณฑ์ retrain (ระบบใช้เอง ไม่ใช่ alert); AUC ต่ำกว่านี้<br />
• trigger drift retrain</td>
</tr>
<tr>
<td>BR-CB-005</td>
<td>ค่า default ของรอบ retrain: retrain_scheduled = on, retrain_drift = on, retrain_cron_months = 3 เดือน, retrain_cron_time = 02:00 (timezone อ้างอิง service)</td>
</tr>
<tr>
<td>BR-CB-006</td>
<td>• Type Classification Rule แต่ละกฎกำหนดค่า churn_type และ recommended action; ลูกค้าที่ effective_tier = Low<br />
• churn_type = "None"; ลูกค้าที่ไม่เข้ากฎใดเลย<br />
• churn_type = "Other" (ประเมินโดย engine)</td>
</tr>
<tr>
<td>BR-CB-007</td>
<td>Scoring (churn_score) มาจากโมเดล XGBoost ส่วน churn_type และ action มาจาก rule engine ทั้งสองส่วนแยกจากกัน</td>
</tr>
<tr>
<td>BR-CB-008</td>
<td>เงื่อนไขในกฎเชื่อมกันแบบ OR: เงื่อนไขแรกใช้ join = IF เงื่อนไขถัดไปใช้ join = OR</td>
</tr>
<tr>
<td>BR-CB-009</td>
<td>ปุ่ม Force Train ต้อง disabled ระหว่างที่ Model Health status = Retraining เพื่อป้องกันการเทรนซ้อน</td>
</tr>
<tr>
<td>BR-CB-010</td>
<td>ทั้ง scheduled retrain และ Force Train ทริกเกอร์ผ่าน CHURN_SERVICE_URL เดียวกัน และเมื่อเสร็จให้อัปเดต Model Health (CB-4)</td>
</tr>
</tbody>
</table>

### 3.3.4 Screen Specification

(รูปที่ n หน้าตั้งค่า Churn — แท็บ Thresholds)

<img src="./.claude/skills/meowskills-docx/output/.media/media/image14.png" style="width:5.90551in;height:4.10105in" />

(รูปที่ n หน้าตั้งค่า Churn — แท็บ Retraining & Force Train)

<img src="./.claude/skills/meowskills-docx/output/.media/media/image15.png" style="width:5.90551in;height:4.10105in" />

(รูปที่ n หน้าตั้งค่า Churn — แท็บ Type Classification Rules)

<img src="./.claude/skills/meowskills-docx/output/.media/media/image16.png" style="width:5.90551in;height:4.10105in" />

(รูปที่ n หน้าตั้งค่า Churn — แท็บ Model Health)

<img src="./.claude/skills/meowskills-docx/output/.media/media/image17.png" style="width:5.90551in;height:4.10105in" />

(รูปที่ n หน้าตั้งค่า Churn — แท็บ Feature Mapping Reference)

<img src="./.claude/skills/meowskills-docx/output/.media/media/image18.png" style="width:5.90551in;height:4.10105in" />

(รูปที่ n หน้าตั้งค่า Churn — แท็บ Factor Visualization)

<img src="./.claude/skills/meowskills-docx/output/.media/media/image19.png" style="width:5.90551in;height:4.10105in" />

ตารางรายละเอียดของหน้าจอ

<table style="width:100%;">
<colgroup>
<col style="width: 18%" />
<col style="width: 15%" />
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 17%" />
<col style="width: 24%" />
</colgroup>
<thead>
<tr>
<th><strong>Field</strong></th>
<th><strong>Type</strong></th>
<th><strong>Required</strong></th>
<th><strong>Editable</strong></th>
<th><strong>Default</strong></th>
<th><strong>Description</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>Tab: Thresholds (CB-1)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>tier_high</td>
<td>Number</td>
<td>Y</td>
<td>Y</td>
<td>0.6</td>
<td>• ค่าขอบบนของการจัดระดับ (0–1); churn_score มากกว่าหรือเท่ากับ ค่านี้<br />
• High และถือเป็น churn alert; ต้องมากกว่า tier_low</td>
</tr>
<tr>
<td>tier_low</td>
<td>Number</td>
<td>Y</td>
<td>Y</td>
<td>0.3</td>
<td>• ค่าขอบล่างของการจัดระดับ (0–1); churn_score มากกว่าหรือเท่ากับ ค่านี้<br />
• Medium มิฉะนั้น Low; ต้องน้อยกว่า tier_high</td>
</tr>
<tr>
<td>Calibration note</td>
<td>Label</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>ข้อความเตือนให้ calibrate ค่า generic 0.3/0.6 ตาม base rate จริง (read-only)</td>
</tr>
<tr>
<td>credit_alert_pct</td>
<td>Number</td>
<td>Y</td>
<td>Y</td>
<td>80</td>
<td>• เปอร์เซ็นต์วงเงินเครดิตที่ใช้แล้วสำหรับแจ้งเตือน (0–100); credit_used_pct มากกว่าหรือเท่ากับ ค่านี้<br />
• credit alert</td>
</tr>
<tr>
<td>drift / min-AUC</td>
<td>Number</td>
<td>Y</td>
<td>Y</td>
<td>0.65</td>
<td>• เกณฑ์ AUC ขั้นต่ำสำหรับ retrain (0–1); AUC ต่ำกว่านี้<br />
• trigger drift retrain</td>
</tr>
<tr>
<td>Tab: Retraining Options + Force Train (CB-2 / CB-5)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>retrain_scheduled</td>
<td>Toggle</td>
<td>Y</td>
<td>Y</td>
<td>on</td>
<td>เปิด/ปิดการเทรนตามรอบเวลา; cron service ใช้ค่านี้</td>
</tr>
<tr>
<td>retrain_drift</td>
<td>Toggle</td>
<td>Y</td>
<td>Y</td>
<td>on</td>
<td>เปิด/ปิดการเทรนเมื่อ AUC ต่ำกว่า min-AUC</td>
</tr>
<tr>
<td>retrain_cron_months</td>
<td>Number</td>
<td>Y</td>
<td>Y</td>
<td>3</td>
<td>ระยะรอบเทรนเป็นเดือน (มากกว่าหรือเท่ากับ 1); แสดงเมื่อ retrain_scheduled = on</td>
</tr>
<tr>
<td>retrain_cron_time</td>
<td>Time</td>
<td>Y</td>
<td>Y</td>
<td>02:00</td>
<td>เวลาเริ่มเทรน (HH:mm); แสดงเมื่อ retrain_scheduled = on; timezone อ้างอิง service</td>
</tr>
<tr>
<td>Force Train</td>
<td>Button</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>ปุ่มสั่งเทรน XGBoost ใหม่ทันที (manual) ผ่าน CHURN_SERVICE_URL (/api/churn/train); disabled ระหว่าง status = Retraining</td>
</tr>
<tr>
<td>Training feedback</td>
<td>Label</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>แสดงผล/ความคืบหน้าหลังกด Force Train; อัปเดต Model Health เมื่อเสร็จ (read-only)</td>
</tr>
<tr>
<td>Tab: Type Classification Rules — List (CB-3)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Name</td>
<td>Label</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>ชื่อกฎ เช่น Financial / Price / Disengagement / Loyalty (read-only ในลิสต์)</td>
</tr>
<tr>
<td>Conditions summary</td>
<td>Label</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>สรุปเงื่อนไขแบบย่อ เช่น credit_used_pct มากกว่า 80 OR overdue_invoice_count มากกว่า 2</td>
</tr>
<tr>
<td>Recommended action</td>
<td>Chip/Tag</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>Recommended Action ของกฎจากลิสต์คงที่</td>
</tr>
<tr>
<td>Action</td>
<td>IconButton</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>ปุ่ม Edit / Delete เปิด rule form</td>
</tr>
<tr>
<td>Tab: Type Classification Rules — Rule Form (CB-3)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Name</td>
<td>Textbox</td>
<td>Y</td>
<td>Y</td>
<td>-</td>
<td>ชื่อกฎ ต้องไม่ว่างและไม่ซ้ำ</td>
</tr>
<tr>
<td>Description</td>
<td>Textarea</td>
<td>N</td>
<td>Y</td>
<td>-</td>
<td>คำอธิบายกฎ</td>
</tr>
<tr>
<td>Parameter</td>
<td>Dropdown</td>
<td>Y</td>
<td>Y</td>
<td>-</td>
<td>พารามิเตอร์เงื่อนไขจาก feature list (days_since_last_order, credit_used_pct, outstanding_balance, overdue_invoice_count, engchiaw_active_flag, loyalty_points_balance)</td>
</tr>
<tr>
<td>Operator</td>
<td>Dropdown</td>
<td>Y</td>
<td>Y</td>
<td>-</td>
<td>ตัวดำเนินการเปรียบเทียบ &gt; &lt; == !=</td>
</tr>
<tr>
<td>Value</td>
<td>Number/Textbox</td>
<td>Y</td>
<td>Y</td>
<td>-</td>
<td>ค่าที่ใช้เปรียบเทียบ ตามชนิดของ parameter</td>
</tr>
<tr>
<td>Join (IF/OR)</td>
<td>Radio</td>
<td>Y</td>
<td>Y</td>
<td>-</td>
<td>การเชื่อมเงื่อนไข: IF (เงื่อนไขแรก) / OR (เงื่อนไขต่อกัน)</td>
</tr>
<tr>
<td>Add / Remove condition</td>
<td>IconButton</td>
<td>N</td>
<td>Y</td>
<td>-</td>
<td>เพิ่ม/ลบแถวเงื่อนไข</td>
</tr>
<tr>
<td>Recommended action</td>
<td>Dropdown</td>
<td>Y</td>
<td>Y</td>
<td>-</td>
<td>Recommended Action จากลิสต์คงที่ (เช่น Credit review + courtesy call / Discount offer / Re-engagement email / Call customer)</td>
</tr>
<tr>
<td>Action description</td>
<td>Textarea</td>
<td>N</td>
<td>Y</td>
<td>-</td>
<td>รายละเอียดสิ่งที่ต้องทำ</td>
</tr>
<tr>
<td>Tab: Model Health (CB-4)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Status</td>
<td>Badge</td>
<td>Y</td>
<td>N</td>
<td>-</td>
<td>สถานะโมเดล Ready / Not Ready / Retraining (สี badge ตามสถานะ)</td>
</tr>
<tr>
<td>Last trained</td>
<td>DateTime</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>เวลาเทรนล่าสุด (read-only)</td>
</tr>
<tr>
<td>AUC</td>
<td>Label</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>ค่า metric AUC ของโมเดล XGBoost (read-only)</td>
</tr>
<tr>
<td>Precision</td>
<td>Label</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>ค่า metric Precision (read-only)</td>
</tr>
<tr>
<td>Recall</td>
<td>Label</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>ค่า metric Recall (read-only)</td>
</tr>
<tr>
<td>F1</td>
<td>Label</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>ค่า metric F1 (read-only)</td>
</tr>
<tr>
<td>Tab: Feature Mapping Reference (CB-6)</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Feature</td>
<td>Label</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>ชื่อ feature เช่น days_since_last_order, credit_used_pct, outstanding_balance/overdue, engchiaw_active_flag, loyalty_points_balance (read-only)</td>
</tr>
<tr>
<td>Source</td>
<td>Label</td>
<td>N</td>
<td>N</td>
<td>-</td>
<td>แหล่งข้อมูล SAP/CRM ที่แม็ปกับ feature เช่น VBAK/VBAP · KNKK/AR · AR (BSID) · Sales Orders+Price Logs · CRM/Loyalty (read-only)</td>
</tr>
</tbody>
</table>

### 3.3.5 Validation Rules

| **Field** | **Validation** | **Error Message** |
|----|----|----|
| tier_high | ต้องเป็นตัวเลข 0–1 และมากกว่า tier_low | "tier_high ต้องอยู่ระหว่าง 0–1 และมากกว่า tier_low" |
| tier_low | ต้องเป็นตัวเลข 0–1 และน้อยกว่า tier_high | "tier_low ต้องอยู่ระหว่าง 0–1 และน้อยกว่า tier_high" |
| credit_alert_pct | ต้องเป็นตัวเลข 0–100 | "credit_alert_pct ต้องอยู่ระหว่าง 0–100" |
| drift / min-AUC | ต้องเป็นตัวเลข 0–1 | "min-AUC ต้องอยู่ระหว่าง 0–1" |
| retrain_cron_months | ต้องเป็นจำนวนเต็ม มากกว่าหรือเท่ากับ 1 | "รอบเทรนต้องเป็นจำนวนเดือนตั้งแต่ 1 ขึ้นไป" |
| retrain_cron_time | ต้องอยู่ในรูปแบบ HH:mm | "เวลาเทรนต้องอยู่ในรูปแบบ HH:mm" |
| Name (Rule) | ต้องไม่ว่างและไม่ซ้ำกับกฎอื่น | "กรุณาระบุชื่อกฎที่ไม่ซ้ำกับกฎที่มีอยู่" |
| Parameter / Operator / Value | ต้องเลือก/กรอกครบทุกเงื่อนไข และ Value ต้องตรงชนิดของ parameter | "กรุณาระบุ parameter, operator และ value ให้ครบทุกเงื่อนไข" |
| Recommended action | ต้องเลือกจากลิสต์คงที่ | "กรุณาเลือก Recommended Action" |

### 3.3.6 Exception Handling

| **Scenario** | **System Response** |
|----|----|
| กด Force Train แล้ว Churn Service (CHURN_SERVICE_URL) ไม่ตอบสนอง/เทรนล้มเหลว | แสดงข้อความแจ้งเตือนว่าการเทรนล้มเหลว คงสถานะโมเดลเดิมไว้ และเปิดปุ่มให้ลองใหม่ ไม่อัปเดต Model Health |
| ดึงข้อมูล Model Health ไม่ได้ (service unavailable) | แสดง banner แจ้งว่าไม่สามารถโหลดสถานะโมเดลได้ พร้อมปุ่ม retry และซ่อน/disable ปุ่ม Force Train จนกว่าจะทราบสถานะ |
| บันทึก threshold ที่ไม่ผ่าน validation (เช่น tier_low มากกว่าหรือเท่ากับ tier_high หรือ % นอกช่วง 0–100) | ไม่บันทึกค่า แสดง error message ที่ field ที่ผิด และคงค่าเดิมไว้ |
| กด Force Train ขณะ status = Retraining | ปุ่มถูก disabled ไว้แล้ว หากถูกเรียกซ้ำ ระบบปฏิเสธคำสั่งและแจ้งว่ากำลังเทรนอยู่ |
| บันทึกกฎ (Save Rule) แล้ว re-evaluate churn_type/action ของลูกค้าล้มเหลว | แจ้งว่าบันทึกกฎสำเร็จแต่การประเมินใหม่ยังไม่เสร็จ/ล้มเหลว พร้อมให้ลอง re-evaluate ใหม่ |
| โหลดรายการ Type Classification Rules ไม่ได้ | แสดง error banner พร้อมปุ่ม retry; ระหว่างโหลดแสดง skeleton rows; หากไม่มีกฎแสดงข้อความ "ยังไม่มีกฎ — กด Add Rule" |

# **AI Functions (Cross-Functional)**

ส่วนนี้ระบุความสามารถ AI ที่ใช้ร่วมกันข้ามหน้าจอ ครอบคลุมทั้งโมดูล Chatbot และ Churn ซึ่งไม่ได้เป็นของหน้าจอใดหน้าจอหนึ่งโดยเฉพาะ แต่เป็น backend capability ที่หลายหน้าเรียกใช้ร่วมกัน เอกสารนี้ระบุพารามิเตอร์ อินพุต และพฤติกรรม/เอาต์พุตของแต่ละฟังก์ชันอย่างชัดเจน พร้อม threshold ทุกค่าตามที่ตั้งไว้ใน Settings (CS, CB) และ glossary กลาง

## **4.1 Conversation Engine & Tool-Calling**

Conversation Engine เป็น tool-calling loop บน LangChain ที่ให้ LLM เลือกเรียก LangChain tool เพื่อดึงข้อมูล transaction (Products / Quotations / Sales Orders / Invoices / Inventory) แบบ real-time โดย LLM ไม่คำนวณเลข (no arithmetic) — ตัวเลขจริงทั้งหมดมาจาก API/tool ที่คืนค่าจริงเท่านั้น กรณีสต็อก inventory tool จะคืน boolean (true/false) ว่ามีของหรือไม่ ไม่คืนจำนวนที่แท้จริง เมื่อ tool ล้มเหลวจะทำให้เกิด escalation reason tool_failure

<table>
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr>
<th><strong>Parameter / Input</strong></th>
<th><strong>Value / Source</strong></th>
<th><strong>Description</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>Data domains</td>
<td>Products / Quotations / Sales Orders / Invoices / Inventory</td>
<td>ขอบเขตข้อมูล transaction ที่ tool เรียกได้</td>
</tr>
<tr>
<td>LLM arithmetic</td>
<td>none (ห้ามคำนวณ)</td>
<td>LLM ไม่คำนวณเลข ตัวเลขมาจาก tool/API จริง</td>
</tr>
<tr>
<td>Inventory/stock tool output</td>
<td>boolean true/false</td>
<td>คืนสถานะมี/ไม่มีของ ไม่คืนจำนวน (CC-6 / CHG-C09)</td>
</tr>
<tr>
<td>Tool binding</td>
<td>LangChain tool-calling loop</td>
<td>LLM เลือก tool ตาม Skill ที่ router เปิด (§4.3)</td>
</tr>
<tr>
<td>Failure behavior</td>
<td>escalation reason tool_failure</td>
<td>• tool ล้มเหลว<br />
• escalate (§4.5)</td>
</tr>
</tbody>
</table>

## **4.2 RAG Retrieval**

RAG Retrieval ค้นคืนบริบทจาก text Knowledge Base ด้วย pgvector cosine similarity ก่อนสร้างคำตอบ อินพุตหลักคือคำถามผู้ใช้ (ทำ embedding ด้วย embeddingModel) และพารามิเตอร์ topK / similarityThreshold / rerank ที่ตั้งใน AI Chat Settings (CS-1) การค้นจะถูกกรองตาม category ที่ enabled และผลลัพธ์ที่ใช้ตอบจะแนบ citation รูปแบบ "Source n" พร้อมคะแนน relevance (score)

| **Parameter / Input** | **Value / Source** | **Description** |
|----|----|----|
| topK | default 5 — settings.topK | จำนวน chunk ที่ดึงมาต่อคำถาม (integer มากกว่าหรือเท่ากับ 1) |
| similarityThreshold | default 0.2 — settings.similarityThreshold | cosine similarity ขั้นต่ำ (0–1) ที่จะรับ chunk |
| rerank | default false — settings.rerank | เปิด/ปิดการจัดอันดับซ้ำ |
| embeddingModel | default text-embedding-3-small (1536-dim) — settings.embeddingModel | โมเดล embedding ของคำถาม/เอกสาร |
| Category filter | KB categories where enabled = true | ค้นเฉพาะหมวดที่เปิดใช้งาน |
| Distance metric | pgvector cosine | เมตริกความคล้าย |
| Output | Citation "Source n" + relevance score | อ้างอิงแหล่งที่ใช้ตอบ |

## **4.3 Skill Router**

Skill Router ให้ LLM เลือก Skill ที่ตรงกับคำถามจากชุด Skill ที่ enabled โดยพิจารณาจาก whenToUse และเรียงตาม priority แล้วต่อ instructions เข้าไปใน system prompt โดยจำกัดจำนวน skill ที่เปิดพร้อมกันไม่เกิน maxActiveSkills แต่ละ Skill map ไปยัง LangChain tool(s) (get\_\*) ที่ Conversation Engine (§4.1) เรียกใช้จริง

| **Parameter / Input** | **Value / Source** | **Description** |
|----|----|----|
| Skill record | { name, whenToUse, instructions, enabled, priority } | ระเบียน skill (Skills SK-1) |
| maxActiveSkills | default 3 — settings.maxActiveSkills (CS-6) | จำนวน skill สูงสุดที่ router เปิดพร้อมกัน |
| Selection input | user query + whenToUse | LLM จับคู่คำถามกับ skill ที่เหมาะสม |
| Ordering | priority | ลำดับความสำคัญของ skill |
| Output | selected LangChain tool(s) get\_\* + system prompt append | tool ที่ผูกให้ engine เรียก |

## **4.4 Guardrails**

Guardrails เป็นกติกาที่ทำงาน ก่อน RAG/agent (pre-RAG) เพื่อกันความเสี่ยง โดยใช้ LLM จำแนกว่าคำถามเข้าเงื่อนไข whenToUse ของ rule ที่ enabled หรือไม่ ระบบใช้กติกาแบบ first-match: rule ที่ priority มาก่อนและตรงเป็นตัวชนะ เมื่อชนะจะทำ action อย่างใดอย่างหนึ่ง — deflect (ตอบด้วย message แล้วจบ คงสถานะเดิม) หรือ escalate (ตอบด้วย message + ตั้ง ESCALATED + เหตุผล guardrail + autoAckMessage)

| **Parameter / Input** | **Value / Source** | **Description** |
|----|----|----|
| Guardrail record | { name, whenToUse, message, action, enabled, priority } | ระเบียน guardrail (GR-1) |
| action | deflect \| escalate | ปฏิเสธและจบ หรือส่งต่อเจ้าหน้าที่ |
| Match policy | first-match by priority | priority แรกที่ตรงชนะ (GR-2) |
| Timing | pre-RAG (ก่อน RAG/agent) | Gate ทำงานก่อนแล้วตัดจบทันที |
| Classifier | LLM | ใช้ LLM จำแนกว่าคำถามเข้า rule ใด |
| Escalate output | ESCALATED + reason guardrail + autoAckMessage | เชื่อมกับ §4.5 |

## **4.5 Escalation & Control Status**

ทุกบทสนทนามี Control Status หนึ่งใน 3 สถานะ: BOT (ค่าเริ่มต้น) / ESCALATED (อยู่ใน pool ยังไม่มีคน claim) / HUMAN (เจ้าหน้าที่ claim แล้ว) การ escalate เกิดได้จาก 4 เหตุผล: low_confidence (ต่ำกว่า confidenceThreshold), guardrail, tool_failure, human_requested เมื่อ escalate บทสนทนาจะเข้าสู่ pool ที่ใช้ร่วมกัน และเจ้าหน้าที่คนใดที่มองเห็น (visibility กำหนดโดย Responsibility Management) สามารถ claim ได้ การ claim ไม่ถูก RM-gate แยกอีกชั้น

<table>
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr>
<th><strong>Parameter / Input</strong></th>
<th><strong>Value / Source</strong></th>
<th><strong>Description</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>Control Status</td>
<td>BOT / ESCALATED / HUMAN</td>
<td>สถานะบทสนทนา (default BOT)</td>
</tr>
<tr>
<td>Escalation reasons</td>
<td>low_confidence, guardrail, tool_failure, human_requested</td>
<td>4 เหตุผลของการส่งต่อ</td>
</tr>
<tr>
<td>confidenceThreshold</td>
<td>default 0.5 — settings.confidenceThreshold (CS-3)</td>
<td>• ต่ำกว่านี้<br />
• low_confidence escalate</td>
</tr>
<tr>
<td>enabledTriggers</td>
<td>default all on — settings.enabledTriggers (CS-3)</td>
<td>เปิด/ปิด trigger: low_confidence / tool_failure / human_requested</td>
</tr>
<tr>
<td>Pool</td>
<td>shared set of ESCALATED, unclaimed</td>
<td>คิวบทสนทนารอ claim</td>
</tr>
<tr>
<td>Claim</td>
<td>• any staff who can see<br />
• HUMAN</td>
<td>visibility จาก Responsibility (RM)</td>
</tr>
</tbody>
</table>

## **4.6 SLA Measurement**

SLA Measurement วัดผล 2 ค่าต่อบทสนทนา คือ first-response duration และ resolve duration โดยเป็นการ วัด (measure) เท่านั้น ไม่ enforce/บล็อก การนับเวลาใช้เฉพาะ เวลาทำการ (business hours) ตามที่ตั้งใน CS-4 เวลานอกเวลาทำการและวันหยุดจะไม่ถูกนับ ค่าเป้าหมาย (targets) ตั้งได้เองใน Settings และหน้า SLA Report (SR) นำไปเทียบและ roll-up ตาม hierarchy

| **Parameter / Input** | **Value / Source** | **Description** |
|----|----|----|
| first-response target | settings.slaFirstResponseTarget (นาที, มากกว่า 0) | เป้าหมายเวลาตอบครั้งแรก (configurable) |
| resolve target | settings.slaResolveTarget (นาที, มากกว่า 0) | เป้าหมายเวลาปิดเคส (configurable) |
| businessHoursEnabled | default on — settings.businessHoursEnabled | on = นับเฉพาะเวลาทำการ; off = 24/7 |
| workingDays | default จ.–ศ. — settings.workingDays | วันทำการที่นับ SLA |
| workStartTime / workEndTime | default 08:30 / 17:30 — settings.workStart/EndTime | ช่วงเวลาทำการต่อวัน |
| timezone | default Asia/Bangkok — settings.timezone | timezone อ้างอิงการคำนวณ |
| holidays\[\] | settings.holidays (optional) | วันหยุดที่ตัดออกจากการนับ |
| Enforcement | measured, not enforced | วัดผลอย่างเดียว ไม่บังคับ |

## **4.7 Churn Scoring (XGBoost)**

• Churn Scoring ใช้โมเดล XGBoost แบบ binary classifier ตอบคำถาม "ลูกค้าเสี่ยงแค่ไหน" อินพุตคือ feature ที่ผ่าน feature engineering จากข้อมูล SAP/CRM เอาต์พุตคือ churn_score (ความน่าจะเป็น 0–1) พร้อม risk_tier (H/M/L) และ feature importance (SHAP) การ map score  
• tier ใช้ threshold tier_high 0.6 และ tier_low 0.3 การข้าม tier_high เข้าโซน High คือ churn alert (ไม่มี score-alert แยก)

หมายเหตุขอบเขตพารามิเตอร์ (Phase 2.1): โมเดล Churn Scoring ใช้พารามิเตอร์หลักได้แก่ Recency, Frequency, Revenue Trend, Volume Trend, Overdue Days, Product / SKU Mix Change, Product Price / Discount, Margin Product by SKU และ Stock Availability; ส่วน Website Engagement และ External Factor เลื่อนไปพัฒนาใน Phase 2.2; พารามิเตอร์กลุ่ม TMS ถูกตัดออกเนื่องจากไม่มีระบบ TMS; และ Credit Utilization เป็นพารามิเตอร์เสริม (optional) ที่ติดตามผ่าน Payment risk Dashboard (monitoring backoffice)

| **Parameter** | **Objective** | **Expected Business Result / Phase** |
|----|----|----|
| **1. Recency** | **ตรวจสอบระยะเวลาตั้งแต่การซื้อครั้งล่าสุดของลูกค้า** | **ระบุลูกค้าที่เริ่มห่างหายจากการสั่งซื้อและมีความเสี่ยง Churn ได้เร็ว · Phase 2.1** |
| **2. Frequency** | **วิเคราะห์การเปลี่ยนแปลงความถี่ในการสั่งซื้อ** | **ตรวจพบพฤติกรรมการซื้อที่ลดลงก่อนลูกค้าหยุดซื้อจริง · Phase 2.1** |
| **3. Revenue Trend** | **วิเคราะห์แนวโน้มยอดขายของลูกค้า** | **ประเมินผลกระทบต่อรายได้และจัดลำดับลูกค้าที่ควรดูแลเร่งด่วน · Phase 2.1** |
| **4. Volume Trend** | **วิเคราะห์แนวโน้มปริมาณการสั่งซื้อ** | **แยกสาเหตุว่าความต้องการสินค้าลดลงจริง หรือเกิดจากปัจจัยด้านราคา · Phase 2.1** |
| **5. Overdue Days** | **วิเคราะห์พฤติกรรมการชำระเงินและวันค้างชำระ** | **ประเมินความเสี่ยงทางการเงินและป้องกันปัญหาหนี้เสีย · Phase 2.1 (Payment risk Dashboard – monitoring backoffice)** |
| **6. Product / SKU Mix Change** | **วิเคราะห์การเปลี่ยนแปลงประเภทสินค้าที่ลูกค้าซื้อ** | **ระบุ Product Group ที่เริ่มสูญเสียส่วนแบ่งให้คู่แข่ง · Phase 2.1** |
| **7. Website Engagement** | **วิเคราะห์การเข้าชมและความสนใจบนช่องทางดิจิทัล** | **ตรวจจับสัญญาณความสนใจที่ลดลงก่อนพฤติกรรมการซื้อเปลี่ยน · Phase 2.2 (ยังไม่รวมในเฟสนี้)** |
| **8. Product Price / Discount** | **วิเคราะห์ผลกระทบของราคาและส่วนลดต่อการซื้อ** | **เข้าใจความอ่อนไหวด้านราคาและวางกลยุทธ์การขายได้เหมาะสม · Phase 2.1** |
| **9. Margin Product by SKU** | **วิเคราะห์กำไรของสินค้าที่ลูกค้าซื้อ** | **ให้ความสำคัญกับลูกค้าที่มีผลกระทบต่อกำไรสูง ไม่ใช่เฉพาะยอดขาย · Phase 2.1** |
| **11. Stock Availability** | **ตรวจสอบความพร้อมในการส่งมอบสินค้า** | **ค้นหาความเสี่ยงที่ลูกค้าเปลี่ยนไปซื้อจากคู่แข่งเนื่องจากสินค้าไม่เพียงพอต่อความต้องการ · Phase 2.1** |
| **Opt. Credit Utilization** | **ติดตามการใช้วงเงินเครดิตของลูกค้า** | **ระบุลูกค้าที่อาจมีข้อจำกัดทางการเงินและมีโอกาสลดคำสั่งซื้อ · Optional (Payment risk Dashboard)** |
| **Opt. External Factor** | **วิเคราะห์ปัจจัยภายนอกที่ส่งผลต่อการซื้อ** | **คาดการณ์ความเสี่ยงจากสภาวะตลาด ราคาน้ำมัน ทองแดง อะลูมิเนียม เศรษฐกิจ หรืออุตสาหกรรม · Phase 2.2 (Sale Forecasting)** |

ตารางต่อไปนี้อธิบายเอาต์พุตและกลไกการให้คะแนนของโมเดล Churn Scoring (XGBoost) ได้แก่ churn_score, การจัดระดับ tier (tier_high / tier_low), effective_tier (override), Feature importance (SHAP) และเงื่อนไขการ retrain

<table>
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr>
<th><strong>Output</strong></th>
<th><strong>Value / Source</strong></th>
<th><strong>Description</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>Model</td>
<td>XGBoost binary classifier</td>
<td>ให้ churn_score/tier + feature importance</td>
</tr>
<tr>
<td>churn_score</td>
<td>0–1 (probability)</td>
<td>เอาต์พุตความน่าจะเป็นการ churn</td>
</tr>
<tr>
<td>tier_high</td>
<td>0.6 — settings (CB-1)</td>
<td>• score มากกว่าหรือเท่ากับ 0.6<br />
• High (= churn alert)</td>
</tr>
<tr>
<td>tier_low</td>
<td>0.3 — settings (CB-1)</td>
<td>• score น้อยกว่า 0.3<br />
• Low; ระหว่าง 0.3–0.6<br />
• Medium</td>
</tr>
<tr>
<td>risk_tier / effective_tier</td>
<td>override_tier ?? risk_tier</td>
<td>tier โมเดล หรือ override; effective_tier ขับการนับ/กรอง/แสดง</td>
</tr>
<tr>
<td>Feature importance</td>
<td>SHAP</td>
<td>อธิบายปัจจัยที่มีผลต่อคะแนน</td>
</tr>
<tr>
<td>Retrain trigger</td>
<td>min-AUC 0.65 / drift (CB-1)</td>
<td>• ต่ำกว่าเกณฑ์<br />
• retrain (§4.10 / Force Train)</td>
</tr>
</tbody>
</table>

## **4.8 Type Classification Rule Engine**

Type Classification Rule Engine เป็นกลไก rule-based ที่ admin ตั้งเองได้ (ไม่ใช่โมเดล) ตอบคำถาม "churn ประเภทไหน + ควรทำอะไร" แต่ละ rule ประกอบด้วย parameter + operator + value (เชื่อมด้วย IF/OR) และ Recommended Action เมื่อแก้กฎระบบจะ re-evaluate churn_type และ action ใหม่ให้ลูกค้าทุกราย กลไกนี้แยกจาก XGBoost scoring (§4.7) โดยสิ้นเชิง

| **Parameter / Input** | **Value / Source** | **Description** |
|----|----|----|
| Rule structure | parameter + operator + value, IF/OR (CB-3) | เงื่อนไขจำแนกประเภท |
| Output | churn_type + Recommended Action | ประเภท churn + การกระทำที่แนะนำ |
| Owner | admin-configurable rule engine | ตั้ง/แก้ได้เอง ไม่ใช่โมเดล |
| Re-evaluation | ทุกลูกค้าเมื่อกฎเปลี่ยน | คำนวณ churn_type/action ใหม่ |
| Relationship | แยกจาก XGBoost | scoring vs classification เป็นคนละส่วน |

## **4.9 Credit-Limit Alert**

Credit-Limit Alert เป็นการแจ้งเตือนแบบ deterministic ที่ ไม่พึ่งโมเดล เลย เงื่อนไขคือ credit_used_pct มากกว่าหรือเท่ากับ credit_alert_pct (default 80%) เมื่อเข้าเงื่อนไขจะเกิด credit alert และลูกค้าจะปรากฏใน Churn Action (CA) inbox ควบคู่กับลูกค้าที่ churn เข้าโซน High ค่า threshold ตั้งได้ใน Churn Board (CB-1)

<table>
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr>
<th><strong>Parameter / Input</strong></th>
<th><strong>Value / Source</strong></th>
<th><strong>Description</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>credit_alert_pct</td>
<td>default 80% — settings (CB-1)</td>
<td>เกณฑ์ % การใช้วงเงินที่ทำให้เกิด alert</td>
</tr>
<tr>
<td>Condition</td>
<td>credit_used_pct มากกว่าหรือเท่ากับ credit_alert_pct</td>
<td>• เข้าเงื่อนไข<br />
• credit alert</td>
</tr>
<tr>
<td>Model dependency</td>
<td>none (deterministic)</td>
<td>อิสระจาก XGBoost</td>
</tr>
<tr>
<td>Consumer</td>
<td>Churn Action (CA) flagged inbox</td>
<td>แสดงคู่กับ churn High</td>
</tr>
</tbody>
</table>

## **4.10 HITL Feedback Loop**

HITL (Human-in-the-loop) Feedback Loop รวบรวมสัญญาณจากมนุษย์เพื่อปรับปรุงคุณภาพระบบ ครอบคลุม chat rating (+1/-1 ต่อข้อความบอท เก็บที่ messages.rating), churn tier override (override_tier + reason) และ action/outcome feedback ที่หน้า Churn Action สัญญาณเหล่านี้ป้อนกลับเข้าสู่การ optimize น้ำหนัก/ปรับปรุงโมเดลและกฎในรอบถัดไป

<table>
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr>
<th><strong>Parameter / Input</strong></th>
<th><strong>Value / Source</strong></th>
<th><strong>Description</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>Chat rating</td>
<td>+1 / -1 — messages.rating (nullable, re-click overwrites)</td>
<td>เรตติงต่อข้อความบอท (Rating)</td>
</tr>
<tr>
<td>Tier override</td>
<td>override_tier + reason (CA)</td>
<td>แก้ tier พร้อมเหตุผล (logged)</td>
</tr>
<tr>
<td>Action/outcome feedback</td>
<td>Churn Action (CA)</td>
<td>บันทึกการกระทำและผลลัพธ์</td>
</tr>
<tr>
<td>Acknowledge</td>
<td>• logged (who + when)<br />
• churn_task_ack</td>
<td>ยืนยันการรับทราบ</td>
</tr>
<tr>
<td>Output</td>
<td>weight optimization / model improvement</td>
<td>ป้อนกลับปรับโมเดล/กฎรอบถัดไป</td>
</tr>
</tbody>
</table>

## **4.11 LLM Provider (OpenRouter)**

ระบบเรียก LLM ผ่าน gateway ที่ตั้งค่าได้ (configurable provider/model) แทนการเรียก OpenAI โดยตรง ค่าเริ่มต้นคือ OpenRouter โดยระบุ provider/model ในรูปแบบ provider/model (เช่น openai/gpt-4.1) และ baseUrl https://openrouter.ai/api/v1 การเปลี่ยน provider/model/key ทำได้เองที่ AI Chat Settings (CS-2) โดยไม่ต้องแก้โค้ด (LangChain รองรับ)

| **Parameter / Input** | **Value / Source** | **Description** |
|----|----|----|
| llmProvider | default openrouter — settings.llmProvider (CS-2) | เลือก/พิมพ์ provider ได้ (configurable) |
| llmModel | default openai/gpt-4.1 — settings.llmModel | รูปแบบ provider/model |
| llmBaseUrl | default https://openrouter.ai/api/v1 — settings.llmBaseUrl | endpoint ของ gateway |
| apiKey | settings.apiKey (masked ••••) | คีย์เข้าถึง provider |
| Integration | LangChain | รองรับการสลับ provider โดยไม่แก้โค้ด (D4) |

# Glossary

หมวดนี้รวบรวมคำศัพท์เทคนิคและคำย่อที่ใช้ในเอกสารฉบับนี้ เพื่อใช้อ้างอิงความหมายให้ตรงกัน

| **Term / Abbreviation** | **Definition** |
|----|----|
| AI (Artificial Intelligence) | ปัญญาประดิษฐ์ ระบบที่จำลองความสามารถในการเรียนรู้และตัดสินใจของมนุษย์ |
| AUC (Area Under the Curve) | ค่าชี้วัดความแม่นยำของโมเดลจำแนก (0–1) ยิ่งสูงยิ่งดี ใช้เป็นเกณฑ์ตัดสินการ retrain โมเดล churn |
| BRD (Business Requirements Document) | เอกสารความต้องการทางธุรกิจที่ใช้อ้างอิงขอบเขตและเป้าหมายของระบบ |
| Churn / Churn Analysis | การที่ลูกค้าเลิกใช้บริการ และการวิเคราะห์ความเสี่ยงที่ลูกค้าจะเลิกใช้ |
| churn_score | ค่าความน่าจะเป็น (0–1) ที่ลูกค้าจะ churn คำนวณโดยโมเดล XGBoost |
| Control Status | สถานะการดูแลบทสนทนา มี 3 แบบ: BOT (บอทดูแล), ESCALATED (รอเจ้าหน้าที่ claim), HUMAN (เจ้าหน้าที่ดูแล) |
| Cosine similarity | วิธีวัดความคล้ายเชิงความหมายระหว่างเวกเตอร์ ใช้ในการค้นคืน (RAG) ด้วย pgvector |
| Credit-Limit Alert | การแจ้งเตือนแบบ deterministic เมื่อยอดใช้วงเงินเครดิต (credit_used_pct) ถึงเกณฑ์ credit_alert_pct |
| effective_tier | ระดับความเสี่ยงที่ใช้งานจริง = override_tier หากมีการ override มิฉะนั้นใช้ risk_tier |
| Embedding | การแปลงข้อความเป็นเวกเตอร์ตัวเลขเพื่อใช้ค้นคืนเชิงความหมาย (โมเดล text-embedding-3-small, 1536 มิติ) |
| Escalation | การส่งต่อบทสนทนาจากบอทไปยังเจ้าหน้าที่ ด้วยเหตุผล low_confidence, guardrail, tool_failure หรือ human_requested |
| FAQ / Quick Prompts | ปุ่มคำถามสำเร็จรูปที่แสดงตอนเริ่มบทสนทนา อาจมีคำตอบสำเร็จรูป (predefinedAnswer) |
| FSD (Functional Specification Document) | เอกสารข้อกำหนดเชิงฟังก์ชันของระบบ (เอกสารฉบับนี้) |
| Guardrail | กติกากันความเสี่ยงที่ประเมินก่อนขั้นตอน RAG/agent เพื่อควบคุมคำถามที่ไม่ควรตอบตรง (deflect หรือ escalate) |
| Handover | กลไก rule-based สำหรับส่งต่อบทสนทนาให้เจ้าหน้าที่ตามเงื่อนไข (enabledTriggers, confidenceThreshold) |
| HITL (Human-in-the-loop) | การนำสัญญาณจากมนุษย์ (rating, override, feedback) มาปรับปรุงโมเดลและกฎในรอบถัดไป |
| Knowledge Base (KB) | ฐานความรู้แบบข้อความที่ใช้ประกอบการตอบของบอทผ่าน RAG |
| LangChain | เฟรมเวิร์กสำหรับสร้างแอปพลิเคชัน LLM และการเรียกใช้เครื่องมือ (tool-calling) |
| LLM (Large Language Model) | โมเดลภาษาขนาดใหญ่ที่ใช้สร้างคำตอบของแชทบอท |
| MOM (Minutes of Meeting) | บันทึกการประชุมที่ใช้อ้างอิงรายการเปลี่ยนแปลงของระบบ |
| On-hand | บทสนทนาที่เจ้าหน้าที่ claim มาดูแลแล้ว (Control Status = HUMAN) |
| OpenRouter | gateway ที่ใช้เรียก LLM จากผู้ให้บริการหลายรายผ่านการตั้งค่า (provider/model/baseUrl) |
| Override (tier) | การปรับระดับความเสี่ยงด้วยมือโดยเจ้าหน้าที่ พร้อมระบุเหตุผล (churn_tier_override) |
| pgvector | ส่วนขยายของ PostgreSQL สำหรับจัดเก็บและค้นหาเวกเตอร์ (vector) |
| RAG (Retrieval-Augmented Generation) | การดึงบริบทจากฐานความรู้มาประกอบก่อนให้ LLM สร้างคำตอบ |
| rerank | การจัดอันดับผลการค้นคืนใหม่เพื่อเพิ่มความเกี่ยวข้องของผลลัพธ์ |
| Responsibility Management (RM) | การกำหนดสิทธิ์การมองเห็นบทสนทนาตามผู้ดูแลโดยตรงและสายบังคับบัญชา (staff_hierarchy, customer_assignment) |
| risk_tier | ระดับความเสี่ยง High/Medium/Low ที่ได้จากโมเดล XGBoost |
| roll-up | การรวมค่าจากผู้ใต้บังคับบัญชาทุกชั้นขึ้นตามลำดับชั้น |
| SAP / CRM | ระบบต้นทางของข้อมูลลูกค้าและธุรกรรมที่ใช้ทำ feature engineering ให้โมเดล churn |
| SHAP | วิธีอธิบายว่าปัจจัย (feature) ใดมีผลต่อคะแนนของโมเดลมากน้อยเพียงใด |
| Skill / Skill Router | ทักษะ/เครื่องมือที่บอทเรียกใช้ และการเลือก skill ที่เหมาะกับบริบทตามค่า maxActiveSkills |
| SLA (Service Level Agreement) | เป้าหมายเวลาการตอบสนอง วัดผล first-response duration และ resolve duration (วัดผล ไม่บังคับ) |
| SSE / WebSocket | ช่องทางส่งข้อมูลแบบ streaming ระหว่างเซิร์ฟเวอร์กับหน้าจอแชท |
| SSOT (Single Source of Truth) | แหล่งข้อมูลอ้างอิงหลักเพียงแหล่งเดียวของระบบ |
| streaming | การแสดงคำตอบทีละ token แบบต่อเนื่องระหว่างที่บอทตอบ |
| Tier threshold (tier_high / tier_low) | ค่าขอบเขตแบ่งระดับความเสี่ยง churn (ค่าปริยาย 0.6 และ 0.3) |
| token | หน่วยย่อยของข้อความที่โมเดลภาษาใช้ประมวลผล |
| Tool / Tool-calling | การให้ LLM เรียกใช้เครื่องมือ (LangChain tool) เพื่อดึงข้อมูลจริงแบบ real-time |
| Type Classification Rule Engine | กลไก rule-based ที่จำแนกประเภท churn (churn_type) และแนะนำ Recommended Action |
| Vector store | ที่จัดเก็บ embedding สำหรับการค้นคืนเชิงความหมาย |
| XGBoost | อัลกอริทึม gradient boosting ที่ใช้เป็นโมเดลให้คะแนนความเสี่ยง churn (binary classifier) |
