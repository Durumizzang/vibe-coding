(function (root, factory) {
  const api = factory();

  if (typeof module === "object" && module.exports) {
    module.exports = api;
  }

  root.TravelPolicy = api;
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  const policyData = {
    metadata: {
      title: "LIG D&A 출장관리규정",
      documentNumber: "LIG-DNA-HR-2025-003",
      establishedDate: "2023년 1월 1일",
      lastRevisedDate: "2025년 3월 1일",
      effectiveDate: "2025년 4월 1일",
      department: "경영지원본부 인재개발팀",
      securityGrade: "사내 (전임직원 공람)",
      version: "v3.2",
    },
    domestic: {
      typeLabel: "국내출장",
      grades: ["사원", "대리", "과장", "차장", "부장", "임원"],
      approval: {
        headline: "출발 전일 18:00까지 직속상급자 승인",
        emergency: "사전승인이 불가하면 출장 당일 구두보고 후 복귀 즉시 소급승인",
      },
      transport: [
        { condition: "편도 100km 미만", guide: "KTX·SRT 이코노미, 고속버스, 자가용" },
        { condition: "편도 100km 이상", guide: "KTX·SRT 이코노미 원칙" },
        { condition: "부장 이상", guide: "KTX·SRT 특실 허용" },
        { condition: "임원", guide: "KTX·SRT 특실 또는 국내항공 이코노미" },
        { condition: "자가용 유류비", guide: "1km당 200원" },
      ],
      lodging: {
        note: "편도 50km 이상이거나 당일 복귀가 불가능한 경우 허용",
        byGrade: {
          사원: { primary: "100,000원", secondary: "80,000원" },
          대리: { primary: "100,000원", secondary: "80,000원" },
          과장: { primary: "120,000원", secondary: "100,000원" },
          차장: { primary: "140,000원", secondary: "120,000원" },
          부장: { primary: "160,000원", secondary: "140,000원" },
          임원: { primary: "250,000원", secondary: "200,000원" },
        },
      },
      dailyAllowance: {
        byGrade: {
          사원: { fullDay: "20,000원", shortTrip: "10,000원" },
          대리: { fullDay: "20,000원", shortTrip: "10,000원" },
          과장: { fullDay: "25,000원", shortTrip: "12,500원" },
          차장: { fullDay: "25,000원", shortTrip: "12,500원" },
          부장: { fullDay: "30,000원", shortTrip: "15,000원" },
          임원: { fullDay: "40,000원", shortTrip: "20,000원" },
        },
        note: "식비는 일비에 포함. 거래처 접대 식사는 별도 접대비로 청구 가능하며 부장급 이상 결재 필요",
      },
      settlementDeadline: "출장복귀 후 5근무일 이내",
      documents: [
        "출장정산서",
        "교통비영수증",
        "숙박영수증(해당시)",
        "기타비용영수증(해당시)",
        "출장결과보고서(선택)",
      ],
    },
    overseas: {
      typeLabel: "해외출장",
      grades: ["사원", "대리", "과장", "차장", "부장", "임원"],
      approval: {
        headline: "출발 7일 전까지 인재개발팀 제출 후 팀장 및 임원 이중승인",
        emergency: "긴급 해외출장은 출발 48시간 전까지 신청 가능하며 사유서 첨부",
      },
      flight: {
        byGrade: {
          사원: { shortHaul: "이코노미", longHaul: "이코노미" },
          대리: { shortHaul: "이코노미", longHaul: "이코노미" },
          과장: { shortHaul: "이코노미", longHaul: "이코노미 (8h+ 비즈니스 허용)" },
          차장: { shortHaul: "이코노미", longHaul: "이코노미 (8h+ 비즈니스 허용)" },
          부장: { shortHaul: "이코노미", longHaul: "비즈니스클래스" },
          임원: { shortHaul: "비즈니스", longHaul: "비즈니스클래스" },
        },
      },
      lodging: {
        note: "선진국 기준. 동남아 80%, 중동·아프리카 120% 적용 가능",
        byGrade: {
          사원: { primary: "USD 120 / EUR 110", secondary: "동남아 80%" },
          대리: { primary: "USD 120 / EUR 110", secondary: "동남아 80%" },
          과장: { primary: "USD 150 / EUR 140", secondary: "동남아 80%" },
          차장: { primary: "USD 150 / EUR 140", secondary: "동남아 80%" },
          부장: { primary: "USD 200 / EUR 180", secondary: "동남아 80%" },
          임원: { primary: "USD 280 / EUR 250", secondary: "동남아 80%" },
        },
      },
      dailyAllowance: {
        byGrade: {
          사원: { fullDay: "$45", shortTrip: "30일 초과 시 80%" },
          대리: { fullDay: "$50", shortTrip: "30일 초과 시 80%" },
          과장: { fullDay: "$60", shortTrip: "30일 초과 시 80%" },
          차장: { fullDay: "$70", shortTrip: "30일 초과 시 80%" },
          부장: { fullDay: "$80", shortTrip: "30일 초과 시 80%" },
          임원: { fullDay: "$100", shortTrip: "30일 초과 시 80%" },
        },
        note: "여권, 비자, 권고 예방접종, 여행자보험은 증빙 및 사전등록 기준 적용",
      },
      settlementDeadline: "귀국 후 7근무일 이내",
      documents: [
        "출장정산서",
        "교통비영수증",
        "숙박영수증",
        "기타비용영수증(해당시)",
        "출장결과보고서",
      ],
    },
    specialRules: [
      "긴급상황 발생 시 즉시 직속상급자에게 전화보고",
      "의료기관 이용 비용은 선지출 후 증빙 기반 실비정산",
      "출장 연장은 사유와 추가 예상경비를 사전보고 후 승인",
      "연속 30일 이상 장기출장은 별도 장기파견 규정 우선 적용",
      "기한 내 정산 미제출 시 차기 출장 승인 제한 및 경위서 요구",
    ],
    revisionHistory: [
      { version: "v1.0", date: "2023-01-01", summary: "최초 제정", approver: "이민준 CFO" },
      { version: "v2.0", date: "2024-01-15", summary: "해외출장 일비 기준 상향, 항공 기준 개정", approver: "이민준 CFO" },
      { version: "v3.0", date: "2024-09-01", summary: "장기출장 특별조항 신설", approver: "이민준 CFO" },
      { version: "v3.2", date: "2025-03-01", summary: "자가용 유류비 단가 인상(180→200원/km)", approver: "박상철 CFO" },
    ],
  };

  function normalizeTravelType(travelType) {
    if (!policyData[travelType]) {
      throw new Error(`Unknown travel type: ${travelType}`);
    }

    return policyData[travelType];
  }

  function getRequiredDocuments(travelType) {
    return normalizeTravelType(travelType).documents.slice();
  }

  function getSettlementDeadline(travelType) {
    return normalizeTravelType(travelType).settlementDeadline;
  }

  function getTravelSummary(travelType, grade) {
    const policy = normalizeTravelType(travelType);
    const lodging = policy.lodging.byGrade[grade];
    const dailyAllowance = policy.dailyAllowance.byGrade[grade];

    if (!lodging || !dailyAllowance) {
      throw new Error(`Unknown grade for ${travelType}: ${grade}`);
    }

    return {
      typeLabel: policy.typeLabel,
      grade,
      approval: policy.approval,
      lodging: {
        primary: {
          label: travelType === "domestic" ? "서울·수도권" : "선진국 기준",
          amount: lodging.primary,
        },
        secondary: {
          label: travelType === "domestic" ? "지방" : "지역 조정",
          amount: lodging.secondary,
        },
        note: policy.lodging.note,
      },
      dailyAllowance: {
        fullDay: dailyAllowance.fullDay,
        shortTrip: dailyAllowance.shortTrip,
        note: policy.dailyAllowance.note,
      },
      flight: travelType === "overseas" ? policy.flight.byGrade[grade] : null,
      transport: travelType === "domestic" ? policy.transport : null,
      settlementDeadline: policy.settlementDeadline,
      documents: getRequiredDocuments(travelType),
    };
  }

  return {
    getRequiredDocuments,
    getSettlementDeadline,
    getTravelSummary,
    policyData,
  };
});
