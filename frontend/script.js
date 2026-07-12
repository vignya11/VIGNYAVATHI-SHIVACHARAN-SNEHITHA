// DriveSafeChain JavaScript

console.log("DriveSafeChain Loaded Successfully");

// Smooth scroll for buttons
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener("click", function(e) {
        e.preventDefault();

        const target = document.querySelector(this.getAttribute("href"));

        if(target){
            target.scrollIntoView({
                behavior: "smooth"
            });
        }
    });
});

// Feature card animation
const cards = document.querySelectorAll(".card");

cards.forEach(card => {

    card.addEventListener("mouseenter", () => {
        card.style.transform = "translateY(-10px)";
    });

    card.addEventListener("mouseleave", () => {
        card.style.transform = "translateY(0)";
    });

});

// Start Detection Button
const btn = document.querySelector(".btn");

if(btn){

    btn.addEventListener("click", () => {

        alert("Opening Driver Detection...");

    });

}

// Navbar shadow while scrolling
window.addEventListener("scroll", () => {

    const nav = document.querySelector("nav");

    if(window.scrollY > 30){

        nav.style.boxShadow = "0 5px 15px rgba(0,0,0,0.2)";

    }else{

        nav.style.boxShadow = "none";

    }

});