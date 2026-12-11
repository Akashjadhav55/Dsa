
const board = document.querySelector(".board")
const blockHeight = 50
const blockWidth = 50

const cols = Math.floor(board.offsetWidth / blockWidth) //22

const rows = Math.floor(board.offsetHeight / blockHeight)  //23
console.log(cols, board.offsetWidth)
console.log(rows, board.offsetHeight)

let intervalId = null
let food = {x: Math}


// for(let i = 0; i<rows *cols; i++){
//     const block = document.createElement("div")
//     block.classList.add("block")
//     board.appendChild(block)
// }

const blocks = []
const snake = [ {x:1, y:1}, 
    {x:1, y:2}, 
    {x:1, y:3}
]

let direction = "down";

for(let row = 0; row<rows; row++){
    for(let col = 0; col<cols; col++){
        const block = document.createElement("div")
        block.classList.add("block");
        board.appendChild(block);
        block.innerText = `${row}-${col}`
        blocks[`${row}-${col}`] = block;  
    }
}

function render(){
    snake.forEach(segment =>{
        // console.log(blocks[`${segment.x}-${segment.y}`])
        blocks[`${segment.x}-${segment.y}`].classList.add("fill")
        
    })   
}

// render()



intervalId = setInterval(()=>{
    let head = null;

    if(direction === "left"){
        head = {x: snake[0].x, y: snake[0].y - 1}
    }
    else if(direction === "right"){
        head = {x: snake[0].x, y: snake[0].y + 1}
    }
    else if(direction === "up"){
        head ={x: snake[0].x - 1, y: snake[0].y}
    }
    else if(direction === "down"){
        head ={x: snake[0].x + 1, y: snake[0].y}
    }

    if(head.x < 0 || head.x >= rows || head.y < 0 || head.y >= cols){
        alert("Game Over")
        clearInterval(intervalId)
    }

    snake.forEach(segment =>{
        blocks[`${segment.x}-${segment.y}`].classList.remove("fill")
    })
    snake.unshift(head)
    snake.pop()


    render()
}, 400);



/*
ArrowUp
ArrowDown
ArrowRight
ArrowLeft
*/


addEventListener("keydown", (event) =>{
    console.log(event.key)
    if(event.key === "ArrowUp"){
        direction = "up"
    }
    else if(event.key === "ArrowDown"){
        direction = "down"
    }
    else if(event.key === "ArrowLeft"){
        direction = "left"
    }
    else if(event.key === "ArrowRight"){
        direction = "right"
    }
})