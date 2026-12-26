// He file kay karta: assessment che prashna (static data).
// Prashna ikde ahet; answers cha scoring backend Python madhe hoto.
export const questions = [
  {q: "What are your main interests?", key: "interests", multi: true, options: [
    ["Technology", "Computers, coding"], ["Science", "Research, experiments"],
    ["Business", "Management, finance"], ["Arts & Design", "Creative, visual arts"],
    ["Teaching", "Helping others learn"], ["Healthcare", "Medicine, care"],
    ["Nature & Environment", "Wildlife, sustainability"], ["Other", "Something else"]]},
  {q: "Which activities do you enjoy most?", key: "activities", multi: true, options: [
    ["Coding / Building apps", ""], ["Working with data & numbers", ""],
    ["Designing screens & visuals", ""], ["Fixing systems & tools", ""],
    ["Research & experiments", ""]]},
  {q: "Which skills do you already know?", key: "skills", multi: true, options: [
    ["Python", ""], ["HTML", ""], ["CSS", ""], ["JavaScript", ""], ["React", ""],
    ["SQL", ""], ["Excel", ""], ["Git", ""], ["Statistics", ""], ["Linux", ""]]},
  {q: "How do you prefer to solve problems?", key: "problem_solving", options: [["Logically, step by step", ""], ["Creatively, new ideas", ""], ["With data and proof", ""], ["By trial and error", ""]]},
  {q: "Which work environment suits you?", key: "environment", options: [["Office team", ""], ["Remote / Work from home", ""], ["Lab / Research", ""], ["Field / On-site", ""]]},
  {q: "What type of projects interest you?", key: "projects", options: [["Websites & apps", ""], ["Data dashboards", ""], ["AI / ML models", ""], ["Cloud & deployment", ""]]},
  {q: "What are your long-term goals?", key: "goals", options: [["Good job & salary", ""], ["Own startup", ""], ["Research / Higher studies", ""], ["Freelancing", ""]]},
  {q: "How do you like to learn?", key: "learning", options: [["Videos & courses", ""], ["Building projects", ""], ["Reading & practice", ""], ["With a mentor", ""]]},
];
