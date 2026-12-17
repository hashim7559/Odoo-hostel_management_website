import { Component, onMounted } from "@odoo/owl";
import { rpc } from "@web/core/network/rpc";
import { Interaction } from "@web/public/interaction";
import { registry } from "@web/core/registry";
import { BlockUI } from "@web/core/ui/block_ui";
console.log(123456789)
export class RoomInteraction extends Interaction {
    static selector = ".demo-class";

    setup() {
        console.log("setup")
        this.rooms = [];
        this.inputValue = "hashim";
        this.el.querySelector(".badge").innerHTML=""
        this.el.querySelector(".rent").innerHTML=""
        // this.emailAlert = this.el.querySelector(".email-alert").innerHTML
        // this.el.querySelector(".email-alert").innerHTML=""
    }

    // async willStart() {
    //     const saved = localStorage.getItem("rooms")
    //     console.log("willStart",saved)
    //     if (saved) {
    //         this.rooms = JSON.parse(saved)
    //     }
    // }
    // dynamicContent={
    //
    //     ".badge" : {
    //         "t-out" : () => "Fa"
    //     }
    // };

    start() {
        console.log("start")

        console.log("item",this.el)
        console.log("item",this.el.querySelector(".demo-op"))
        this.addListener(this.el.querySelector(".demo-op"), "change",() =>{
            this.demo()
        })
        this.addListener(this.el.querySelector("button"),"click",() =>{
            console.log("submit button triggered!")
            this.submitButton()
        })
    }
    async submitButton(){

        const email = this.el.querySelector("#email")
        console.log(email.value)
        const result = await rpc("/student_registration/email/rpc",{
            email:email.value
        })
        if (result){

            console.log(this.el.querySelectorAll(".email-alert"))
            console.log(this.emailAlert)
            // this.el.querySelector(".email-alert").innerHTML = this.emailAlert
            // this.el.querySelector(".email-alert-val").innerHTML = "<strong>Email id</strong> Already registered."
        }
        else{
            this.el.querySelector(".email-alert").innerHTML=""

        }
    }
    async demo(){

        const room = this.el.querySelector(".demo-op")
        console.log(room.value)
        const facility= this.el.querySelector(".badge");
        const rent = this.el.querySelector(".rent");
        if(room.value !== "select"){
            let result = await rpc("/student_registration/rpc",{
                name: room.value
            });

            facility.innerHTML = ""
            facility.append(result["facilities"])

            rent.innerHTML = ""
            rent.append(result["rent"])
        }
        else{
            facility.innerHTML=""
            rent.innerHTML=""
        }



    }
}
registry.category("public.interactions").add("hostel_management_website.website", RoomInteraction)


