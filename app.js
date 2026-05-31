const knowledgeBase = {
  bugs: [
    {
      id: "BUG-001",
      label: "Error 500 saving reports",
      solution:
        "Increase the timeout to 30 seconds in Settings > Advanced > Performance. If the issue persists, split reports above 10,000 rows.",
    },
    {
      id: "BUG-002",
      label: "SSO login failure",
      solution:
        "Clear browser cookies and retry SSO. If the issue persists, ask the customer to refresh the IdP token and confirm domain mapping.",
    },
    {
      id: "BUG-003",
      label: "Charts not loading",
      solution:
        "Ask the customer to hard refresh and disable extensions that block scripts. If still broken, collect console logs.",
    },
  ],
  questions: [
    {
      id: "FAQ-001",
      label: "Export to Excel",
      solution: "Go to Reports > Export > choose Excel (.xlsx). The export limit is 50,000 rows per file.",
    },
    {
      id: "FAQ-002",
      label: "Add a user",
      solution: "Go to Admin > Users > Add New. Administrator permission is required.",
    },
    {
      id: "FAQ-003",
      label: "Configure alerts",
      solution: "Go to Settings > Alerts > Add Rule. Alerts can be sent by email, SMS or webhook.",
    },
  ],
  features: [
    {
      id: "FEAT-001",
      label: "Slack integration",
      solution: "Native Slack integration is under review. Use webhook notifications through Zapier as a workaround.",
    },
    {
      id: "FEAT-002",
      label: "Dark mode",
      solution: "Dark mode is planned. Use a browser extension as a temporary workaround.",
    },
  ],
};

const operators = [
  { name: "Maya Chen", role: "Support Lead", load: 7, avatar: "MC", focus: "enterprise accounts" },
  { name: "Daniel Brooks", role: "L1 Analyst", load: 5, avatar: "DB", focus: "how-to tickets" },
  { name: "Priya Shah", role: "Escalation Manager", load: 4, avatar: "PS", focus: "urgent incidents" },
  { name: "Lucas Reed", role: "Solutions Engineer", load: 4, avatar: "LR", focus: "technical bugs" },
];

const tickets = [
  ["TICK-1001", "Acme Operations", "How do I export the monthly KPI report to Excel?", "Daniel Brooks", "QUESTION", "low", "open", "12m"],
  ["TICK-1002", "Northstar Labs", "URGENT: the platform is down for all users.", "Priya Shah", "URGENT", "critical", "open", "18m"],
  ["TICK-1003", "Commerce Cloud Co.", "Error 500 when saving a large revenue report.", "Lucas Reed", "BUG", "medium", "open", "26m"],
  ["TICK-1004", "Brightdesk", "ETA for native Slack integration?", "Maya Chen", "FEATURE", "low", "open", "31m"],
  ["TICK-1005", "MegaCorp Industries", "Critical API vulnerability exposes other customers' data.", "Priya Shah", "URGENT", "critical", "open", "42m"],
  ["TICK-1006", "Atlas Finance", "SSO login stopped working after domain migration.", "Lucas Reed", "BUG", "high", "open", "48m"],
  ["TICK-1007", "Fieldwise", "How can I add a new user with billing permissions?", "Daniel Brooks", "QUESTION", "low", "open", "55m"],
  ["TICK-1008", "CoreBridge", "Dashboard charts do not load for the executive team.", "Lucas Reed", "BUG", "medium", "open", "1h"],
  ["TICK-1009", "Summit Retail", "Can alerts be sent to a webhook?", "Daniel Brooks", "QUESTION", "low", "open", "1h 12m"],
  ["TICK-1010", "OmniParts", "Need dark mode for overnight operations team.", "Maya Chen", "FEATURE", "low", "open", "1h 20m"],
  ["TICK-1011", "Riverline Health", "Several users are locked out after password reset.", "Lucas Reed", "BUG", "high", "open", "1h 31m"],
  ["TICK-1012", "Vector Freight", "Report exports are timing out for large datasets.", "Lucas Reed", "BUG", "medium", "open", "1h 44m"],
  ["TICK-1013", "BluePeak Energy", "Can we schedule weekly email reports?", "Daniel Brooks", "QUESTION", "low", "open", "2h"],
  ["TICK-1014", "Cedar Foods", "Webhook payload does not match our CRM schema.", "Maya Chen", "FEATURE", "medium", "open", "2h 11m"],
  ["TICK-1015", "MarketGrid", "URGENT: invoice analytics are unavailable before board meeting.", "Priya Shah", "URGENT", "critical", "open", "2h 24m"],
  ["TICK-1016", "HelioWorks", "Need to remove an inactive admin user.", "Daniel Brooks", "QUESTION", "low", "open", "2h 39m"],
  ["TICK-1017", "Cobalt Legal", "A report saved yesterday is missing charts today.", "Lucas Reed", "BUG", "medium", "open", "3h"],
  ["TICK-1018", "NimbleHR", "Can Slack alerts include customer segment metadata?", "Maya Chen", "FEATURE", "medium", "open", "3h 18m"],
  ["TICK-1019", "Oak & Stone", "Login works in Chrome but not Safari.", "Lucas Reed", "BUG", "medium", "open", "3h 40m"],
  ["TICK-1020", "Beacon Robotics", "How do I configure SMS threshold alerts?", "Daniel Brooks", "QUESTION", "low", "open", "4h"],
].map(([id, customer, subject, owner, category, severity, sourceStatus, age]) => ({
  id,
  customer,
  product: "PlatformAnalytics Pro",
  subject,
  ticket: subject,
  owner,
  category,
  severity,
  sourceStatus,
  age,
}));

const templates = {
  outage: {
    customer: "Northstar Labs",
    ticket: "URGENT: the platform is completely down for all 200 users and we are losing revenue every minute.",
  },
  security: {
    customer: "MegaCorp Industries",
    ticket: "We found a critical API security vulnerability and can access other customers' data. We need a response within one hour.",
  },
  question: {
    customer: "Acme Operations",
    ticket: "Hi, I need to export the monthly report data to Excel. How do I do that?",
  },
};

const agentBlueprints = [
  {
    key: "triage",
    initials: "TA",
    name: "Triage Agent",
    purpose: "Classifies category, severity, routing and confidence before any response is drafted.",
    input: "Raw ticket text, customer context and queue metadata.",
    tool: "Rules plus knowledge signals for incident, bug, feature and how-to detection.",
    output: "Structured decision: category, severity, route and rationale.",
  },
  {
    key: "resolution",
    initials: "RA",
    name: "Resolution Agent",
    purpose: "Searches approved knowledge and drafts a safe customer response when the case is low-risk.",
    input: "Ticket plus the triage decision.",
    tool: "Knowledge-base search with source IDs.",
    output: "Draft answer, source reference and match list.",
  },
  {
    key: "review",
    initials: "QA",
    name: "Review Agent",
    purpose: "Acts as the quality gate before anything automated reaches the customer.",
    input: "Draft response, source and severity.",
    tool: "Safety, completeness and source-quality checks.",
    output: "Approved or rejected with feedback.",
  },
  {
    key: "escalation",
    initials: "EA",
    name: "Escalation Agent",
    purpose: "Turns risky or unresolved cases into a human-ready specialist briefing.",
    input: "Full trace, customer issue and previous agent outputs.",
    tool: "Owner selection, SLA policy and briefing template.",
    output: "Specialist, SLA, customer note and internal briefing.",
  },
];

const state = {
  selectedTicket: tickets[0],
  filters: { search: "", category: "all", status: "all" },
};

const text = (value) => String(value || "").toLowerCase();

function triage(ticket) {
  const body = text(ticket.ticket || ticket.subject);
  if (body.includes("vulnerability") || body.includes("other customers") || body.includes("security")) {
    return { agent: "Triage Agent", category: "URGENT", severity: "critical", decision: "ESCALATE", confidence: 0.98, rationale: "Security risk and possible customer data exposure." };
  }
  if (body.includes("down") || body.includes("urgent") || body.includes("unavailable")) {
    return { agent: "Triage Agent", category: "URGENT", severity: "critical", decision: "ESCALATE", confidence: 0.94, rationale: "Service outage or business-critical interruption." };
  }
  if (body.includes("error") || body.includes("login") || body.includes("charts") || body.includes("timeout") || body.includes("missing")) {
    return { agent: "Triage Agent", category: "BUG", severity: body.includes("sso") || body.includes("locked") ? "high" : "medium", decision: "RESOLVE_HERE", confidence: 0.82, rationale: "Known technical symptom with likely knowledge base coverage." };
  }
  if (body.includes("slack") || body.includes("integration") || body.includes("dark mode") || body.includes("webhook")) {
    return { agent: "Triage Agent", category: "FEATURE", severity: "low", decision: "RESOLVE_HERE", confidence: 0.76, rationale: "Product request or integration question with a documented workaround." };
  }
  return { agent: "Triage Agent", category: "QUESTION", severity: "low", decision: "RESOLVE_HERE", confidence: 0.88, rationale: "Common operational question suitable for L1 automation." };
}

function searchKb(ticket, category) {
  const body = text(ticket.ticket || ticket.subject);
  const categoryMap = { BUG: "bugs", QUESTION: "questions", FEATURE: "features" };
  const bucket = knowledgeBase[categoryMap[category]] || [];
  const matches = bucket
    .map((item) => {
      const haystack = text(`${item.label} ${item.solution}`);
      const score = haystack.split(/\W+/).filter((word) => word.length > 3 && body.includes(word)).length;
      return { ...item, score };
    })
    .filter((item) => item.score > 0)
    .sort((a, b) => b.score - a.score);
  return matches.slice(0, 2);
}

function resolve(ticket, triageResult) {
  if (triageResult.decision === "ESCALATE") {
    return { agent: "Resolution Agent", skipped: true, resolved: false, answer: "Skipped because the ticket is high-risk and should not be auto-resolved.", source: null, matches: [] };
  }
  const matches = searchKb(ticket, triageResult.category);
  const best = matches[0];
  if (!best) {
    return { agent: "Resolution Agent", resolved: false, answer: "No reliable approved answer was found in the knowledge base.", source: null, matches };
  }
  return { agent: "Resolution Agent", resolved: true, answer: best.solution, source: best.id, matches };
}

function review(resolution, triageResult) {
  const approved = resolution.resolved && resolution.source && triageResult.severity !== "critical";
  return {
    agent: "Review Agent",
    status: approved ? "APPROVED" : "REJECTED",
    feedback: approved ? "Response is sourced, clear and low-risk." : "Unsafe or insufficiently sourced. Route to a human specialist.",
  };
}

function escalate(ticket, triageResult, resolution, reviewResult) {
  const body = text(ticket.ticket || ticket.subject);
  let specialist = "security";
  if (body.includes("down") || body.includes("unavailable")) specialist = "infra/devops";
  if (triageResult.category === "BUG" && triageResult.severity !== "critical") specialist = "backend";
  const sla = triageResult.severity === "critical" ? "1 hour" : triageResult.severity === "high" ? "4 hours" : "1 business day";
  return {
    agent: "Escalation Agent",
    specialist,
    sla,
    briefing: `${ticket.customer}: ${ticket.ticket || ticket.subject}. Category=${triageResult.category}. Severity=${triageResult.severity}. ${resolution?.source ? `Attempted source=${resolution.source}.` : "No safe automated response sent."}`,
    customerNote: "We received the case and routed it to the right specialist. We will send an update within the stated SLA.",
    reviewStatus: reviewResult?.status || "N/A",
  };
}

function processTicket(ticket) {
  const trace = [];
  const triageResult = triage(ticket);
  trace.push(triageResult);

  const resolution = resolve(ticket, triageResult);
  if (!resolution.skipped) trace.push(resolution);

  const reviewResult = resolution.skipped ? null : review(resolution, triageResult);
  if (reviewResult) trace.push(reviewResult);

  if (triageResult.decision === "ESCALATE" || !reviewResult || reviewResult.status === "REJECTED") {
    const escalation = escalate(ticket, triageResult, resolution, reviewResult);
    trace.push(escalation);
    return { status: "ESCALATED", triage: triageResult, resolution, review: reviewResult, escalation, trace, matches: resolution.matches || [] };
  }

  return { status: "RESOLVED", triage: triageResult, resolution, review: reviewResult, escalation: null, trace, matches: resolution.matches || [] };
}

function processedTickets() {
  return tickets.map((ticket) => ({ ...ticket, result: processTicket(ticket) }));
}

function statusFor(ticket) {
  const result = processTicket(ticket);
  if (result.status === "ESCALATED") return "ESCALATED";
  if (ticket.id.endsWith("8") || ticket.id.endsWith("4")) return "IN_REVIEW";
  return "RESOLVED";
}

function renderMetrics() {
  const rows = processedTickets();
  const resolved = rows.filter((row) => statusFor(row) === "RESOLVED").length;
  const escalated = rows.filter((row) => statusFor(row) === "ESCALATED").length;
  const urgent = rows.filter((row) => row.result.triage.severity === "critical").length;
  const deflection = Math.round((resolved / rows.length) * 100);
  const metrics = [
    ["Active tickets", rows.length, "+6 today"],
    ["Auto-resolved", resolved, `${deflection}% deflection`],
    ["Escalated", escalated, "human-owned"],
    ["Critical", urgent, "1h SLA"],
  ];
  document.querySelector("#metric-grid").innerHTML = metrics
    .map(([label, value, hint]) => `<article class="metric-card"><span>${label}</span><strong>${value}</strong><small>${hint}</small></article>`)
    .join("");
}

function renderCategoryBars() {
  const rows = processedTickets();
  const categories = ["QUESTION", "BUG", "FEATURE", "URGENT"];
  document.querySelector("#category-bars").innerHTML = categories
    .map((category) => {
      const count = rows.filter((row) => row.result.triage.category === category).length;
      const width = Math.max(8, Math.round((count / rows.length) * 100));
      return `<div class="bar-row"><div><strong>${category}</strong><span>${count} tickets</span></div><div class="bar-track"><span style="width:${width}%"></span></div></div>`;
    })
    .join("");
}

function renderOperators() {
  document.querySelector("#operator-list").innerHTML = operators
    .map((operator) => `<article class="operator"><span class="avatar">${operator.avatar}</span><div><strong>${operator.name}</strong><small>${operator.role} - ${operator.focus}</small></div><b>${operator.load}</b></article>`)
    .join("");
}

function renderActivity() {
  const rows = processedTickets().slice(0, 7);
  document.querySelector("#activity-feed").innerHTML = rows
    .map((row) => `<article class="activity-item"><span class="${row.result.status === "ESCALATED" ? "dot red" : "dot green"}"></span><div><strong>${row.id} - ${row.result.status}</strong><p>${row.customer} - ${row.result.triage.rationale}</p></div></article>`)
    .join("");
}

function filteredTickets() {
  const query = text(state.filters.search);
  return processedTickets().filter((row) => {
    const rowStatus = statusFor(row);
    const matchesSearch = !query || text(`${row.id} ${row.customer} ${row.subject} ${row.owner}`).includes(query);
    const matchesCategory = state.filters.category === "all" || row.result.triage.category === state.filters.category;
    const matchesStatus = state.filters.status === "all" || rowStatus === state.filters.status;
    return matchesSearch && matchesCategory && matchesStatus;
  });
}

function renderQueue() {
  const rows = filteredTickets();
  document.querySelector("#visible-count").textContent = `${rows.length} shown`;
  document.querySelector("#ticket-table").innerHTML = `
    <div class="table-header"><span>Ticket</span><span>Class</span><span>Status</span><span>Owner</span><span>Age</span></div>
    ${rows
      .map((row) => {
        const active = row.id === state.selectedTicket.id ? " active" : "";
        const status = statusFor(row);
        return `<button class="table-row${active}" data-ticket="${row.id}">
          <span><strong>${row.id}</strong><small>${row.customer}<br>${row.subject}</small></span>
          <span><b class="tag">${row.result.triage.category}</b><small>${row.result.triage.severity}</small></span>
          <span><b class="status-text ${status.toLowerCase()}">${status}</b><small>${row.result.triage.decision}</small></span>
          <span>${row.owner}</span>
          <span>${row.age}</span>
        </button>`;
      })
      .join("")}`;
}

function renderWorkbench(ticket = state.selectedTicket) {
  state.selectedTicket = ticket;
  const result = processTicket(ticket);
  document.querySelector("#selected-customer").textContent = ticket.customer;
  document.querySelector("#selected-title").textContent = `${ticket.id || "SIM-001"} - ${ticket.product || "PlatformAnalytics Pro"}`;
  document.querySelector("#selected-ticket").textContent = ticket.ticket || ticket.subject;
  const pill = document.querySelector("#selected-status");
  pill.textContent = result.status;
  pill.classList.toggle("escalated", result.status === "ESCALATED");
  document.querySelector("#agent-cards").innerHTML = renderAgentCards(result);
  document.querySelector("#customer-response").textContent = result.status === "RESOLVED" ? result.resolution.answer : result.escalation.customerNote;
  document.querySelector("#escalation-briefing").textContent = result.escalation ? result.escalation.briefing : "No escalation needed. The response is approved for customer delivery.";
  document.querySelector("#agent-chat").innerHTML = renderAgentChat(result);
  document.querySelector("#trace-output").textContent = JSON.stringify(result.trace, null, 2);
  renderAgentDemo(result);
}

function renderAgentCards(result) {
  const agents = [
    ["TA", "Triage", result.triage.rationale, result.triage.confidence],
    ["RA", "Resolution", result.resolution.answer, result.resolution.resolved ? 0.86 : 0.42],
    ["QA", "Review", result.review?.feedback || "Skipped for direct escalation.", result.review?.status === "APPROVED" ? 0.9 : 0.55],
    ["EA", "Escalation", result.escalation ? `${result.escalation.specialist} - SLA ${result.escalation.sla}` : "Not required.", result.escalation ? 0.95 : 0.2],
  ];
  return agents
    .map(([avatar, name, detail, confidence]) => `<article class="agent-card"><span class="avatar agent">${avatar}</span><div><strong>${name}</strong><p>${detail}</p><small>confidence ${Math.round(confidence * 100)}%</small></div></article>`)
    .join("");
}

function renderAgentChat(result) {
  return result.trace
    .map((step) => `<article class="chat-line"><span class="avatar agent">${step.agent.split(" ").map((word) => word[0]).join("").slice(0, 2)}</span><div><strong>${step.agent}</strong><p>${step.rationale || step.answer || step.feedback || step.briefing}</p></div></article>`)
    .join("");
}

function renderAgentDemo(result = processTicket(state.selectedTicket)) {
  const grid = document.querySelector("#agent-demo-grid");
  const contracts = document.querySelector("#agent-contract-list");
  if (!grid || !contracts) return;

  const runtime = {
    triage: {
      status: `${result.triage.category} / ${result.triage.severity}`,
      evidence: result.triage.rationale,
      output: result.triage.decision,
    },
    resolution: {
      status: result.resolution.skipped ? "Skipped" : result.resolution.resolved ? "Answered" : "No source",
      evidence: result.resolution.answer,
      output: result.resolution.source || "No approved source",
    },
    review: {
      status: result.review?.status || "Skipped",
      evidence: result.review?.feedback || "Direct escalation for high-risk ticket.",
      output: result.review?.status || "Human route",
    },
    escalation: {
      status: result.escalation ? "Prepared" : "Not needed",
      evidence: result.escalation ? result.escalation.briefing : "The reviewed response is safe to send.",
      output: result.escalation ? `${result.escalation.specialist} / ${result.escalation.sla}` : "Resolved",
    },
  };

  grid.innerHTML = agentBlueprints
    .map((agent) => {
      const run = runtime[agent.key];
      return `<article class="agent-demo-card">
        <div class="agent-demo-title">
          <span class="avatar agent">${agent.initials}</span>
          <div>
            <strong>${agent.name}</strong>
            <small>${agent.purpose}</small>
          </div>
        </div>
        <dl>
          <div><dt>Input</dt><dd>${agent.input}</dd></div>
          <div><dt>Action</dt><dd>${agent.tool}</dd></div>
          <div><dt>Current output</dt><dd>${run.output}</dd></div>
          <div><dt>Evidence</dt><dd>${run.evidence}</dd></div>
        </dl>
        <b class="agent-demo-status">${run.status}</b>
      </article>`;
    })
    .join("");

  contracts.innerHTML = agentBlueprints
    .map((agent) => `<article class="contract-item"><strong>${agent.name}</strong><p>${agent.output}</p></article>`)
    .join("");
}

function renderAll() {
  renderMetrics();
  renderCategoryBars();
  renderOperators();
  renderActivity();
  renderQueue();
  renderWorkbench(state.selectedTicket);
  renderAgentDemo();
  updateDeviceIndicator();
}

function getDeviceType(width) {
  if (width < 640) return { icon: "MO", label: "Mobile" };
  if (width < 1024) return { icon: "TB", label: "Tablet" };
  if (width < 1600) return { icon: "PC", label: "Desktop" };
  return { icon: "TV", label: "TV / Wide" };
}

function updateDeviceIndicator() {
  const width = window.innerWidth || document.documentElement.clientWidth;
  const device = getDeviceType(width);
  document.querySelector("#device-icon").textContent = device.icon;
  document.querySelector("#device-label").textContent = device.label;
  document.querySelector("#device-size").textContent = `${width}px`;
}

document.addEventListener("click", (event) => {
  const tab = event.target.closest("[data-view]");
  if (tab) {
    document.querySelectorAll(".tab").forEach((item) => item.classList.toggle("active", item === tab));
    document.querySelectorAll(".view").forEach((view) => view.classList.toggle("active", view.id === `view-${tab.dataset.view}`));
  }

  const ticketButton = event.target.closest("[data-ticket]");
  if (ticketButton) {
    const ticket = tickets.find((item) => item.id === ticketButton.dataset.ticket);
    if (ticket) {
      renderWorkbench(ticket);
      renderQueue();
      document.querySelector('[data-view="workbench"]').click();
    }
  }

  const templateButton = event.target.closest("[data-template]");
  if (templateButton) {
    const template = templates[templateButton.dataset.template];
    document.querySelector("#custom-customer").value = template.customer;
    document.querySelector("#custom-ticket").value = template.ticket;
  }

  if (event.target.id === "clear-filters") {
    state.filters = { search: "", category: "all", status: "all" };
    document.querySelector("#search-input").value = "";
    document.querySelector("#category-filter").value = "all";
    document.querySelector("#status-filter").value = "all";
    renderQueue();
  }

  if (event.target.id === "run-custom-ticket") {
    const ticket = {
      id: "SIM-001",
      customer: document.querySelector("#custom-customer").value || "Custom Customer",
      product: "PlatformAnalytics Pro",
      subject: "Custom simulation",
      ticket: document.querySelector("#custom-ticket").value,
      owner: "AI Pod",
      age: "now",
    };
    renderWorkbench(ticket);
  }
});

document.addEventListener("input", (event) => {
  if (event.target.id === "search-input") {
    state.filters.search = event.target.value;
    renderQueue();
  }
});

document.addEventListener("change", (event) => {
  if (event.target.id === "category-filter") {
    state.filters.category = event.target.value;
    renderQueue();
  }
  if (event.target.id === "status-filter") {
    state.filters.status = event.target.value;
    renderQueue();
  }
});

window.addEventListener("resize", updateDeviceIndicator);

renderAll();
