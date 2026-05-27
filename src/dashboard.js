const appState = {
  travelType: "domestic",
  grade: "과장",
};

const els = {
  documentNumber: document.querySelector("#documentNumber"),
  department: document.querySelector("#department"),
  lastRevisedDate: document.querySelector("#lastRevisedDate"),
  securityGrade: document.querySelector("#securityGrade"),
  docVersion: document.querySelector("#docVersion"),
  effectiveDate: document.querySelector("#effectiveDate"),
  gradeSelect: document.querySelector("#gradeSelect"),
  summaryTitle: document.querySelector("#summaryTitle"),
  lodgingPrimaryLabel: document.querySelector("#lodgingPrimaryLabel"),
  lodgingPrimaryAmount: document.querySelector("#lodgingPrimaryAmount"),
  lodgingSecondaryLabel: document.querySelector("#lodgingSecondaryLabel"),
  lodgingSecondaryAmount: document.querySelector("#lodgingSecondaryAmount"),
  dailyFullDay: document.querySelector("#dailyFullDay"),
  dailyShortLabel: document.querySelector("#dailyShortLabel"),
  dailyShortTrip: document.querySelector("#dailyShortTrip"),
  lodgingNote: document.querySelector("#lodgingNote"),
  dailyNote: document.querySelector("#dailyNote"),
  approvalHeadline: document.querySelector("#approvalHeadline"),
  approvalEmergency: document.querySelector("#approvalEmergency"),
  travelGuide: document.querySelector("#travelGuide"),
  settlementDeadline: document.querySelector("#settlementDeadline"),
  documentList: document.querySelector("#documentList"),
  specialRuleList: document.querySelector("#specialRuleList"),
  revisionList: document.querySelector("#revisionList"),
};

function setText(element, value) {
  element.textContent = value;
}

function renderMetadata() {
  const { metadata } = window.TravelPolicy.policyData;

  setText(els.documentNumber, metadata.documentNumber);
  setText(els.department, metadata.department);
  setText(els.lastRevisedDate, metadata.lastRevisedDate);
  setText(els.securityGrade, metadata.securityGrade);
  setText(els.docVersion, metadata.version);
  setText(els.effectiveDate, `${metadata.effectiveDate} 적용`);
}

function renderGradeOptions() {
  const grades = window.TravelPolicy.policyData[appState.travelType].grades;

  if (!grades.includes(appState.grade)) {
    appState.grade = grades[0];
  }

  els.gradeSelect.innerHTML = grades
    .map((grade) => `<option value="${grade}" ${grade === appState.grade ? "selected" : ""}>${grade}</option>`)
    .join("");
}

function renderTravelGuide(summary) {
  if (summary.transport) {
    els.travelGuide.innerHTML = summary.transport
      .map((item) => `<div><span>${item.condition}</span><strong>${item.guide}</strong></div>`)
      .join("");
    return;
  }

  els.travelGuide.innerHTML = `
    <div><span>단거리 4시간 미만</span><strong>${summary.flight.shortHaul}</strong></div>
    <div><span>장거리 4시간 이상</span><strong>${summary.flight.longHaul}</strong></div>
    <div><span>항공 기준</span><strong>직항 우선, 직급별 좌석 기준 적용</strong></div>
  `;
}

function renderDocuments(summary) {
  els.documentList.innerHTML = summary.documents
    .map((documentName) => `<li><span aria-hidden="true"></span>${documentName}</li>`)
    .join("");
}

function renderSpecialRules() {
  els.specialRuleList.innerHTML = window.TravelPolicy.policyData.specialRules
    .map((rule) => `<li>${rule}</li>`)
    .join("");
}

function renderRevisionHistory() {
  els.revisionList.innerHTML = window.TravelPolicy.policyData.revisionHistory
    .map(
      (item) => `
        <div class="timeline-item">
          <span>${item.date}</span>
          <strong>${item.version}</strong>
          <p>${item.summary}</p>
          <small>${item.approver}</small>
        </div>
      `,
    )
    .join("");
}

function renderDashboard() {
  renderGradeOptions();

  const summary = window.TravelPolicy.getTravelSummary(appState.travelType, appState.grade);

  setText(els.summaryTitle, `${summary.typeLabel} · ${summary.grade}`);
  setText(els.lodgingPrimaryLabel, summary.lodging.primary.label);
  setText(els.lodgingPrimaryAmount, summary.lodging.primary.amount);
  setText(els.lodgingSecondaryLabel, summary.lodging.secondary.label);
  setText(els.lodgingSecondaryAmount, summary.lodging.secondary.amount);
  setText(els.dailyFullDay, summary.dailyAllowance.fullDay);
  setText(els.dailyShortLabel, appState.travelType === "domestic" ? "8시간 미만" : "장기출장");
  setText(els.dailyShortTrip, summary.dailyAllowance.shortTrip);
  setText(els.lodgingNote, summary.lodging.note);
  setText(els.dailyNote, summary.dailyAllowance.note);
  setText(els.approvalHeadline, summary.approval.headline);
  setText(els.approvalEmergency, summary.approval.emergency);
  setText(els.settlementDeadline, summary.settlementDeadline);

  renderTravelGuide(summary);
  renderDocuments(summary);
}

function bindEvents() {
  document.querySelectorAll("[data-travel-type]").forEach((button) => {
    button.addEventListener("click", () => {
      appState.travelType = button.dataset.travelType;

      document.querySelectorAll("[data-travel-type]").forEach((candidate) => {
        candidate.classList.toggle("active", candidate === button);
      });

      renderDashboard();
    });
  });

  els.gradeSelect.addEventListener("change", (event) => {
    appState.grade = event.target.value;
    renderDashboard();
  });
}

renderMetadata();
renderSpecialRules();
renderRevisionHistory();
bindEvents();
renderDashboard();
