function makeRequest(url, method, csrfToken, onload) {
    const xhr = new XMLHttpRequest();
    xhr.open(method, url);
    xhr.setRequestHeader("X-CSRFToken", csrfToken);
    xhr.onload = onload;
    xhr.send();
}

function onClick(event) {
    event.preventDefault();
    const link = event.currentTarget;

    makeRequest(link.href, link.dataset.method, link.dataset.csrfToken, (event) => {
        const xhr = event.target;
        console.log(xhr.status, xhr.response);

        if (xhr.status === 200) {
            const data = JSON.parse(xhr.response);
            link.querySelector('.likes_count').textContent = data.likes_count;
            link.classList.toggle('liked', data.liked);
            link.dataset.method = data.liked ? "DELETE" : "POST";
        }
    });
}

window.addEventListener('load', ()=>{
    const likes = document.querySelectorAll(".like_button");
    likes.forEach((like)=>{
        like.addEventListener('click', onClick)
        console.log('LIKE:', like);
    });
})