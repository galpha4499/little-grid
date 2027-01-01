// Mature content treatment — optional, default off.
// Gritty injuries, darker atmosphere, intense dialogue, human cost.
// Non-explicit; dignity for royal daughters; focus on invading army/commanders.

window.MATURE = localStorage.getItem('bharat-mature') === '1';

function setMature(on) {
  window.MATURE = !!on;
  localStorage.setItem('bharat-mature', on ? '1' : '0');
  if (typeof draw === 'function') draw(); // refresh if possible
}

// Extended lines for mature mode
const MATURE_LINES = {
  column: 'A heavy column has left the Umayyad camp. Qasim’s men know the old fort holds the king’s daughters. They mean to take them.',
  threat: 'From the walls: “They will not take us quietly. Hold the gate.”',
  found: 'Surya Devi, voice low: “They were coming for us. Lead us out before the next wave.”',
  safe: 'Surya Devi and Parimal Devi are inside the fort. The people hear it and take up arms.',
  aftermath: 'The field is quiet. Too many will not stand again.',
  fear: 'A runner: “The horsemen are circling the fort. They want the princesses.”'
};

function matureSay(key, x, y, kind) {
  if (!window.MATURE) return;
  const line = MATURE_LINES[key];
  if (line && typeof say === 'function') say(0, line, x, y, kind || 'war');
}

// Call from story or host when appropriate
