import { Component, onMounted } from "@odoo/owl";
import { rpc } from "@web/core/network/rpc";
import { Interaction } from "@web/public/interaction";
import { registry } from "@web/core/registry";
console.log(123456789)
export class RoomInteraction extends Interaction {
    static selector = ".demo-class";

    setup() {
        console.log("setup")
        this.rooms = [];
        this.inputValue = "hashim";
    }

    // async willStart() {
    //     const saved = localStorage.getItem("rooms")
    //     console.log("willStart",saved)
    //     if (saved) {
    //         this.rooms = JSON.parse(saved)
    //     }
    // }
    dynamicContent={
        ".demo-op":{
            "t-on-click": () => this.demo()
        }
    };

    start() {
        this.renderRoom();
        console.log("start")

        console.log("item",this.el)
        console.log("item",this.el.querySelector(".demo-op"))
        // this.addListener(this.el, "click", () => {
        //     this.demo()
        // });
    }
    async demo(){
        console.log("onchangeddd")
        console.log("item",this.el.querySelectorAll(".demo-op"))
        console.log(this.el.querySelectorAll(".op"))
        let options = this.el.querySelectorAll(".op")
        console.log(options.length)
        for(let i=1; i<=options.length;i++)
        {
            console.log("hy")
        }
        console.log(options[1].innerHTML)
        let result = await rpc("/student_registration/rpc",{
            name: options[1].innerHTML
        });
        console.log("RPC result:",result)
    }

    renderRoom() {
        const container = this.el.querySelector(".demo-op")
        // this.removeChildren(container, false);
        console.log("container")
        console.log(container)


    }

    saveRoom() {
        localStorage.setItem("rooms", JSON.stringify(this.rooms))
        console.log("demoooo")
        console.log(localStorage.setItem("rooms", JSON.stringify(this.rooms)))
    }

    destroy() {
        this.saveRoom()
    }
}
registry.category("public.interactions").add("hostel_management_website.website", RoomInteraction)


