const API_BASE = window.location.origin.includes("localhost") ||
                 window.location.origin.includes("127.0.0.1")
  ? "http://127.0.0.1:8010"
  : "http://backend:8010";

const themeToggle = document.querySelector("[data-theme-toggle]");
const root = document.documentElement;
const modal = document.getElementById("hero-modal");
const modalTitle = document.getElementById("modal-title");
const modalText = document.getElementById("modal-text");
const heroesContainer = document.getElementById("heroes-container");
const newsContainer = document.getElementById("news-container");

let heroesState = [];

themeToggle?.addEventListener("click", () => {
  const current = root.getAttribute("data-theme");
  root.setAttribute("data-theme", current === "dark" ? "light" : "dark");
});

function openHeroModal(heroId) {
  const hero = heroesState.find((item) => item.id === heroId);
  if (!hero) return;

  modalTitle.textContent = hero.name;
  modalText.textContent = `${hero.role} • ${hero.difficulty}. ${hero.description}`;
  modal.classList.add("is-open");
  modal.setAttribute("aria-hidden", "false");
}

document.querySelectorAll("[data-close-modal]").forEach((element) => {
  element.addEventListener("click", () => {
    modal.classList.remove("is-open");
    modal.setAttribute("aria-hidden", "true");
  });
});

document.addEventListener("keydown", (event) => {
  if (event.key === "Escape") {
    modal.classList.remove("is-open");
    modal.setAttribute("aria-hidden", "true");
  }
});

function renderHeroes(heroes) {
  heroesContainer.innerHTML = "";

  if (!heroes.length) {
    heroesContainer.innerHTML = "<p>Герои пока отсутствуют.</p>";
    return;
  }

  heroes.forEach((hero) => {
    const article = document.createElement("article");
    article.className = "hero-card";

    article.innerHTML = `
      <div class="hero-card__top">
        <span class="hero-card__role">${hero.role}</span>
        <h3>${hero.name}</h3>
      </div>
      <p><strong>Сложность:</strong> ${hero.difficulty}</p>
      <p>${hero.description}</p>
      <button class="btn btn--small" type="button">Подробнее</button>
    `;

    const button = article.querySelector("button");
    button.addEventListener("click", () => openHeroModal(hero.id));

    heroesContainer.appendChild(article);
  });
}

function renderNews(newsItems) {
  newsContainer.innerHTML = "";

  if (!newsItems.length) {
    newsContainer.innerHTML = "<p>Новостей пока нет.</p>";
    return;
  }

  newsItems.forEach((item, index) => {
    const article = document.createElement("article");
    article.className = "timeline__item";

    article.innerHTML = `
      <span class="timeline__date">${item.tag}</span>
      <h3>${item.title}</h3>
      <p>${item.content}</p>
    `;

    newsContainer.appendChild(article);
  });
}

async function loadHeroes() {
  try {
    const response = await fetch(`${API_BASE}/api/heroes`);
    if (!response.ok) {
      throw new Error(`Ошибка загрузки героев: ${response.status}`);
    }

    const data = await response.json();
    heroesState = data;
    renderHeroes(data);
  } catch (error) {
    console.error(error);
    heroesContainer.innerHTML = "<p>Не удалось загрузить героев с backend.</p>";
  }
}

async function loadNews() {
  try {
    const response = await fetch(`${API_BASE}/api/news`);
    if (!response.ok) {
      throw new Error(`Ошибка загрузки новостей: ${response.status}`);
    }

    const data = await response.json();
    renderNews(data);
  } catch (error) {
    console.error(error);
    newsContainer.innerHTML = "<p>Не удалось загрузить новости с backend.</p>";
  }
}

async function initPage() {
  await loadHeroes();
  await loadNews();
}

initPage();