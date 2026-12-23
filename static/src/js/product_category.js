/** @odoo-module */
import { renderToElement } from "@web/core/utils/render";
import { Interaction } from "@web/public/interaction";
import { registry } from "@web/core/registry";
import { rpc } from "@web/core/network/rpc";

export class RoomAvailable extends Interaction {
   static selector = '.room_section';
   async willStart(){
       console.log("starttt")
       const result = await rpc('/get_available_room', {});
       console.log(result)
       if(result){
           const uniq = luxon.DateTime.now().ts
           console.log(uniq)
           const demo = renderToElement('hostel_management_website.room_data', {'result': result,'uniq':uniq});
           console.log(32123, this)

           this.el.replaceChildren(demo)
       }
   }


}
registry.category("public.interactions").add("hostel_management_website.available_template_room", RoomAvailable)