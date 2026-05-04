/* ============================================================
   TRAVEL GUIDE & PLANNER — main.js
   Handles: scroll-top, destination filters, trip planner form,
            itinerary builder, budget calculator, contact form
   ============================================================ */

/* ─────────────────────────────────────────
   1. SCROLL-TO-TOP BUTTON
───────────────────────────────────────── */
(function initScrollTop() {
  const btn = document.getElementById('scrollTopBtn');
  if (!btn) return;
  window.addEventListener('scroll', () => {
    btn.classList.toggle('visible', window.scrollY > 300);
  });
})();


/* ─────────────────────────────────────────
   2. DESTINATION SEARCH & FILTER
   (destinations.html)
───────────────────────────────────────── */
(function initDestinationFilters() {
  const searchInput  = document.getElementById('searchInput');
  const regionFilter = document.getElementById('regionFilter');
  const typeFilter   = document.getElementById('typeFilter');
  const clearBtn     = document.getElementById('clearFilters');
  const countNum     = document.getElementById('countNum');
  const noResults    = document.getElementById('noResults');
  const grid         = document.getElementById('destinationsGrid');

  if (!searchInput || !grid) return;

  const items = Array.from(grid.querySelectorAll('.dest-item'));

  function applyFilters() {
    const query  = searchInput.value.trim().toLowerCase();
    const region = regionFilter ? regionFilter.value : 'all';
    const type   = typeFilter   ? typeFilter.value   : 'all';

    let visible = 0;

    items.forEach(item => {
      const name    = (item.dataset.name   || '').toLowerCase();
      const itemReg = (item.dataset.region || '').toLowerCase();
      const itemTyp = (item.dataset.type   || '').toLowerCase();

      const matchSearch = !query  || name.includes(query);
      const matchRegion = region === 'all' || itemReg === region;
      const matchType   = type   === 'all' || itemTyp === type;

      const show = matchSearch && matchRegion && matchType;
      item.classList.toggle('hidden', !show);
      if (show) visible++;
    });

    if (countNum) countNum.textContent = visible;
    if (noResults) noResults.classList.toggle('hidden', visible > 0);
  }

  searchInput.addEventListener('input', applyFilters);
  if (regionFilter) regionFilter.addEventListener('change', applyFilters);
  if (typeFilter)   typeFilter.addEventListener('change', applyFilters);

  if (clearBtn) {
    clearBtn.addEventListener('click', () => {
      searchInput.value = '';
      if (regionFilter) regionFilter.value = 'all';
      if (typeFilter)   typeFilter.value   = 'all';
      applyFilters();
    });
  }

  applyFilters();
})();


/* ─────────────────────────────────────────
   3. TRIP PLANNER FORM
   (trip-planner.html)
───────────────────────────────────────── */
(function initTripPlannerForm() {
  const form         = document.getElementById('tripForm');
  if (!form) return;

  const tripName     = document.getElementById('tripName');
  const destinations = document.getElementById('destinations');
  const startDate    = document.getElementById('startDate');
  const endDate      = document.getElementById('endDate');
  const travelers    = document.getElementById('travelers');

  const previewBox      = document.getElementById('tripPreview');
  const previewDuration = document.getElementById('previewDuration');
  const previewTravelers= document.getElementById('previewTravelers');
  const previewDates    = document.getElementById('previewDates');

  // Set min date to today
  const today = new Date().toISOString().split('T')[0];
  if (startDate) startDate.min = today;
  if (endDate)   endDate.min   = today;

  function showError(id, show) {
    const el = document.getElementById(id);
    if (el) el.classList.toggle('show', show);
  }

  function updatePreview() {
    if (!startDate.value || !endDate.value) {
      if (previewBox) previewBox.classList.add('hidden');
      return;
    }
    const start = new Date(startDate.value);
    const end   = new Date(endDate.value);
    if (end <= start) {
      if (previewBox) previewBox.classList.add('hidden');
      return;
    }
    const days = Math.ceil((end - start) / (1000 * 60 * 60 * 24));
    if (previewBox)      previewBox.classList.remove('hidden');
    if (previewDuration) previewDuration.textContent = days + ' day' + (days !== 1 ? 's' : '');
    if (previewDates)    previewDates.textContent =
      start.toLocaleDateString('en-PK', { month:'short', day:'numeric' }) + ' – ' +
      end.toLocaleDateString('en-PK', { month:'short', day:'numeric', year:'numeric' });
  }

  if (startDate) startDate.addEventListener('change', () => {
    if (endDate && endDate.value && endDate.value < startDate.value) endDate.value = '';
    if (endDate) endDate.min = startDate.value;
    updatePreview();
  });
  if (endDate) endDate.addEventListener('change', updatePreview);
  if (travelers && previewTravelers) {
    travelers.addEventListener('input', () => {
      previewTravelers.textContent = travelers.value || '1';
    });
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    let valid = true;

    // Validate trip name
    if (!tripName.value.trim()) {
      showError('tripNameError', true);
      valid = false;
    } else {
      showError('tripNameError', false);
    }

    // Validate destinations
    const selected = destinations ? Array.from(destinations.selectedOptions) : [];
    if (selected.length === 0) {
      showError('destinationsError', true);
      valid = false;
    } else {
      showError('destinationsError', false);
    }

    // Validate start date
    if (!startDate.value) {
      showError('startDateError', true);
      valid = false;
    } else {
      showError('startDateError', false);
    }

    // Validate end date
    if (!endDate.value || endDate.value <= startDate.value) {
      showError('endDateError', true);
      valid = false;
    } else {
      showError('endDateError', false);
    }

    // Validate travelers
    if (!travelers.value || parseInt(travelers.value) < 1) {
      showError('travelersError', true);
      valid = false;
    } else {
      showError('travelersError', false);
    }

    if (valid) {
      // Redirect to trip detail page (backend will handle real saving)
      window.location.href = 'trip-detail.html';
    }
  });
})();

/* Traveler counter buttons */
function changeTravelers(delta) {
  const input = document.getElementById('travelers');
  if (!input) return;
  const current = parseInt(input.value) || 1;
  const next = Math.max(1, Math.min(50, current + delta));
  input.value = next;
  const preview = document.getElementById('previewTravelers');
  if (preview) preview.textContent = next;
}


/* ─────────────────────────────────────────
   4. ITINERARY BUILDER
   (trip-detail.html)
───────────────────────────────────────── */
function toggleAddItemForm() {
  const form = document.getElementById('addItemForm');
  if (!form) return;
  const isHidden = form.classList.contains('hidden');
  form.classList.toggle('hidden', !isHidden);
  form.classList.toggle('active', isHidden);
  if (isHidden) form.scrollIntoView({ behavior: 'smooth', block: 'center' });
}

function addItineraryItem() {
  const day      = document.getElementById('newItemDay');
  const activity = document.getElementById('newItemActivity');
  const dest     = document.getElementById('newItemDest');
  const time     = document.getElementById('newItemTime');
  const notes    = document.getElementById('newItemNotes');

  if (!activity || !activity.value.trim()) {
    activity.style.borderColor = 'var(--danger)';
    activity.focus();
    return;
  }
  activity.style.borderColor = '';

  const dayVal      = day      ? day.value      : '1';
  const activityVal = activity ? activity.value : '';
  const destVal     = dest     ? dest.value     : '';
  const timeVal     = time     ? time.value     : '';
  const notesVal    = notes    ? notes.value    : '';

  // Find the matching day block or create note
  const timeDisplay = timeVal || '--:--';
  const destDisplay = destVal ? `<i class="fas fa-map-pin me-1"></i>${destVal}` : '';
  const noteDisplay = notesVal ? ` &nbsp;·&nbsp; ${notesVal}` : '';

  const newRow = document.createElement('div');
  newRow.className = 'itinerary-item';
  newRow.innerHTML = `
    <div class="itinerary-item-time">${timeDisplay}</div>
    <div class="itinerary-item-info">
      <div class="activity">${activityVal}</div>
      <div class="dest-note">${destDisplay}${noteDisplay}</div>
    </div>
    <button class="btn-danger-custom" style="padding:5px 10px; font-size:0.78rem;" onclick="deleteItem(this)">
      <i class="fas fa-trash"></i>
    </button>
  `;

  // Append to the last itinerary day block as a simple approach
  const dayBlocks = document.querySelectorAll('.itinerary-day');
  if (dayBlocks.length > 0) {
    dayBlocks[dayBlocks.length - 1].appendChild(newRow);
  }

  // Reset form
  if (activity) activity.value = '';
  if (dest)     dest.value     = '';
  if (time)     time.value     = '';
  if (notes)    notes.value    = '';

  toggleAddItemForm();
  newRow.scrollIntoView({ behavior: 'smooth', block: 'center' });
}

function deleteItem(btn) {
  const item = btn.closest('.itinerary-item');
  if (item) {
    item.style.opacity = '0';
    item.style.transition = 'opacity 0.25s';
    setTimeout(() => item.remove(), 250);
  }
}


/* ─────────────────────────────────────────
   5. BUDGET CALCULATOR
   (trip-detail.html)
───────────────────────────────────────── */
function toggleAddBudgetForm() {
  const form = document.getElementById('addBudgetForm');
  if (!form) return;
  const isHidden = form.classList.contains('hidden');
  form.classList.toggle('hidden', !isHidden);
  form.classList.toggle('active', isHidden);
  if (isHidden) form.scrollIntoView({ behavior: 'smooth', block: 'center' });
}

const CATEGORY_CLASSES = {
  transport: 'cat-transport',
  hotel:     'cat-hotel',
  food:      'cat-food',
  activity:  'cat-activity',
  shopping:  'cat-shopping',
  other:     'cat-other',
};

const CATEGORY_ICONS = {
  transport: 'fa-plane',
  hotel:     'fa-bed',
  food:      'fa-utensils',
  activity:  'fa-ticket-alt',
  shopping:  'fa-shopping-bag',
  other:     'fa-ellipsis-h',
};

function addBudgetItem() {
  const cat  = document.getElementById('newBudgetCat');
  const desc = document.getElementById('newBudgetDesc');
  const cost = document.getElementById('newBudgetCost');

  let valid = true;
  if (!cat  || !cat.value)           { if(cat)  cat.style.borderColor='var(--danger)'; valid=false; } else { cat.style.borderColor=''; }
  if (!desc || !desc.value.trim())   { if(desc) desc.style.borderColor='var(--danger)'; valid=false; } else { desc.style.borderColor=''; }
  if (!cost || !cost.value || parseFloat(cost.value) < 0) { if(cost) cost.style.borderColor='var(--danger)'; valid=false; } else { cost.style.borderColor=''; }

  if (!valid) return;

  const catVal  = cat.value;
  const descVal = desc.value.trim();
  const costVal = parseFloat(cost.value);
  const catClass = CATEGORY_CLASSES[catVal] || 'cat-other';
  const catIcon  = CATEGORY_ICONS[catVal]   || 'fa-ellipsis-h';
  const catLabel = catVal.charAt(0).toUpperCase() + catVal.slice(1);

  const tbody = document.getElementById('budgetTableBody');
  if (!tbody) return;

  const tr = document.createElement('tr');
  tr.innerHTML = `
    <td><span class="budget-category-badge ${catClass}"><i class="fas ${catIcon} me-1"></i>${catLabel}</span></td>
    <td>${descVal}</td>
    <td style="text-align:right; font-weight:600;">${costVal.toLocaleString()}</td>
    <td style="text-align:center;">
      <button class="btn-danger-custom" style="padding:4px 9px; font-size:0.75rem;" onclick="deleteBudgetItem(this)">
        <i class="fas fa-times"></i>
      </button>
    </td>
  `;
  tbody.appendChild(tr);

  recalcBudget();

  cat.value  = '';
  desc.value = '';
  cost.value = '';
  toggleAddBudgetForm();
}

function deleteBudgetItem(btn) {
  const row = btn.closest('tr');
  if (row) {
    row.style.opacity = '0';
    row.style.transition = 'opacity 0.25s';
    setTimeout(() => { row.remove(); recalcBudget(); }, 250);
  }
}

function recalcBudget() {
  const tbody = document.getElementById('budgetTableBody');
  if (!tbody) return;

  const rows = tbody.querySelectorAll('tr');
  let total = 0;
  rows.forEach(row => {
    const cells = row.querySelectorAll('td');
    if (cells.length >= 3) {
      const costText = cells[2].textContent.replace(/,/g, '').trim();
      total += parseFloat(costText) || 0;
    }
  });

  const totalEl     = document.getElementById('totalBudget');
  const summaryEl   = document.getElementById('totalBudgetSummary');
  const perPersonEl = document.getElementById('perPersonBudget');

  const formatted = 'PKR ' + total.toLocaleString();
  if (totalEl)   totalEl.textContent   = formatted;
  if (summaryEl) summaryEl.textContent = formatted;

  if (perPersonEl) {
    // Try to read traveler count from summary panel
    const travelersEl = document.querySelector('.summary-item .s-value');
    // Use 1 as fallback
    let count = 1;
    const allSummaryVals = document.querySelectorAll('.summary-item');
    allSummaryVals.forEach(item => {
      if (item.querySelector('.s-label') &&
          item.querySelector('.s-label').textContent.trim() === 'Travelers') {
        count = parseInt(item.querySelector('.s-value').textContent) || 1;
      }
    });
    const perPerson = count > 0 ? (total / count) : total;
    perPersonEl.textContent = 'PKR ' + perPerson.toLocaleString(undefined, { maximumFractionDigits: 0 });
  }
}


/* ─────────────────────────────────────────
   6. TRIP DELETE MODAL
   (trip-list.html & trip-detail.html)
───────────────────────────────────────── */
function confirmDelete(btn, tripName) {
  const nameEl = document.getElementById('deleteTripName');
  if (nameEl && tripName) nameEl.textContent = `"${tripName}"`;

  const confirmBtn = document.getElementById('confirmDeleteBtn');
  if (confirmBtn && btn) {
    confirmBtn.onclick = () => {
      const card = btn.closest('.trip-card');
      if (card) {
        card.style.opacity = '0';
        card.style.transition = 'opacity 0.3s';
        setTimeout(() => card.remove(), 300);
      }
      const modal = bootstrap.Modal.getInstance(document.getElementById('deleteModal'));
      if (modal) modal.hide();
    };
  }

  const modalEl = document.getElementById('deleteModal');
  if (modalEl) {
    const modal = new bootstrap.Modal(modalEl);
    modal.show();
  }
}


/* ─────────────────────────────────────────
   7. CONTACT FORM VALIDATION
   (contact.html)
───────────────────────────────────────── */
(function initContactForm() {
  const form    = document.getElementById('contactForm');
  if (!form) return;

  const msgArea = document.getElementById('message');
  const charCountEl = document.getElementById('charCount');

  if (msgArea && charCountEl) {
    msgArea.addEventListener('input', () => {
      const len = msgArea.value.length;
      charCountEl.textContent = `${len} / 1000 characters`;
      charCountEl.style.color = len > 900 ? 'var(--danger)' : 'var(--gray-text)';
      if (len > 1000) msgArea.value = msgArea.value.substring(0, 1000);
    });
  }

  function showErr(id, show) {
    const el = document.getElementById(id);
    if (el) el.classList.toggle('show', show);
  }

  function validateEmail(email) {
    return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    let valid = true;

    const name    = document.getElementById('fullName');
    const email   = document.getElementById('email');
    const subject = document.getElementById('subject');
    const message = document.getElementById('message');

    if (!name || !name.value.trim())               { showErr('nameError',    true);  valid = false; } else { showErr('nameError',    false); }
    if (!email || !validateEmail(email.value))      { showErr('emailError',   true);  valid = false; } else { showErr('emailError',   false); }
    if (!subject || !subject.value.trim())          { showErr('subjectError', true);  valid = false; } else { showErr('subjectError', false); }
    if (!message || !message.value.trim())          { showErr('messageError', true);  valid = false; } else { showErr('messageError', false); }

    if (valid) {
      // Show success message
      const successAlert = document.getElementById('successAlert');
      if (successAlert) {
        successAlert.classList.remove('hidden');
        successAlert.scrollIntoView({ behavior: 'smooth', block: 'center' });
      }
      form.reset();
      if (charCountEl) charCountEl.textContent = '0 / 1000 characters';
      // Hide success after 6 seconds
      setTimeout(() => {
        if (successAlert) successAlert.classList.add('hidden');
      }, 6000);
    }
  });

  // Live validation on blur
  ['fullName', 'email', 'subject', 'message'].forEach(id => {
    const el = document.getElementById(id);
    if (!el) return;
    el.addEventListener('blur', () => {
      if (id === 'email') {
        showErr('emailError', !validateEmail(el.value));
      } else {
        const errId = id === 'fullName' ? 'nameError' : id + 'Error';
        showErr(errId, !el.value.trim());
      }
    });
    el.addEventListener('input', () => {
      const errId = id === 'fullName' ? 'nameError' : id === 'email' ? 'emailError' : id + 'Error';
      if (el.value.trim()) showErr(errId, false);
    });
  });
})();


/* ─────────────────────────────────────────
   8. GOOGLE MAPS INIT (destination-detail.html)
   Called by the Maps script callback
───────────────────────────────────────── */
function initMap() {
  const mapEl = document.getElementById('map');
  if (!mapEl || typeof google === 'undefined') return;

  // Read lat/lng from data attributes if present, else default to Hunza
  const lat = parseFloat(mapEl.dataset.lat) || 36.3167;
  const lng = parseFloat(mapEl.dataset.lng) || 74.6500;
  const label = mapEl.dataset.label || 'Destination';

  const position = { lat, lng };
  const map = new google.maps.Map(mapEl, {
    zoom: 10,
    center: position,
    mapTypeId: 'terrain',
    styles: [
      { featureType: 'water', elementType: 'geometry', stylers: [{ color: '#a2daf2' }] },
      { featureType: 'landscape', elementType: 'geometry', stylers: [{ color: '#f0f0e8' }] },
    ],
  });
  new google.maps.Marker({
    position,
    map,
    title: label,
    icon: {
      url: 'data:image/svg+xml;charset=UTF-8,' + encodeURIComponent(
        '<svg xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 36 36">' +
        '<circle cx="18" cy="18" r="16" fill="#1a3c5e" stroke="#fff" stroke-width="3"/>' +
        '<circle cx="18" cy="18" r="6" fill="#f5a623"/>' +
        '</svg>'
      ),
      scaledSize: new google.maps.Size(36, 36),
      anchor: new google.maps.Point(18, 18),
    },
  });
}


/* ─────────────────────────────────────────
   9. ACTIVE NAV LINK HIGHLIGHT
───────────────────────────────────────── */
(function highlightActiveNav() {
  const page = window.location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('.nav-link').forEach(link => {
    const href = link.getAttribute('href') || '';
    if (href === page || (page === '' && href === 'index.html')) {
      link.classList.add('active');
    }
  });
})();


/* ─────────────────────────────────────────
   10. SMOOTH CARD APPEAR ANIMATION
───────────────────────────────────────── */
(function initCardAnimations() {
  if (!window.IntersectionObserver) return;
  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.style.opacity = '1';
        entry.target.style.transform = 'translateY(0)';
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.1 });

  document.querySelectorAll('.dest-card, .feature-card, .trip-card, .contact-info-card').forEach(card => {
    card.style.opacity = '0';
    card.style.transform = 'translateY(20px)';
    card.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
    observer.observe(card);
  });
})();
